import json
import subprocess
from pathlib import Path
import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, partial_trace

def test_browser_qiskit_parity():
    rng = np.random.default_rng(42)
    cases = []
    expected = []
    for n in range(1, 7):
        circuit = QuantumCircuit(n)
        gates = []
        for gate in ["H", "X", "Y", "Z", "S", "T", "RX", "RY", "RZ", "CX", "CP"] * 2:
            q = int(rng.integers(n))
            g = dict(gate=gate, q=q)
            if gate in ("CX", "CP"):
                if n == 1:
                    continue
                control = (q + 1) % n
                g["control"] = control
                args = [control, q]
            else:
                args = [q]
            if gate in ("RX", "RY", "RZ", "CP"):
                angle = float(rng.uniform(-np.pi, np.pi))
                g["angle"] = angle
                args.insert(0, angle)
            getattr(circuit, gate.lower())(*args)
            gates.append(g)
            state = Statevector.from_instruction(circuit)
            rho = partial_trace(state, [j for j in range(n) if j != q]).data
            cases.append(dict(n=n, gates=list(gates), q=q))
            expected.append((state.data, rho))
    script = """import {simulate,diagnostics} from './web/engine.mjs';
    let input='';for await(const chunk of process.stdin)input+=chunk;
    console.log(JSON.stringify(JSON.parse(input).map(c=>{const s=simulate(c.n,c.gates);return {s,d:diagnostics(s,c.q)}})));"""
    result = subprocess.run(["node", "--input-type=module", "-e", script],
                            input=json.dumps(cases), text=True, capture_output=True,
                            check=True, cwd=Path(__file__).resolve().parents[1])
    for actual, (state, rho) in zip(json.loads(result.stdout), expected, strict=True):
        np.testing.assert_allclose([v["re"]+1j*v["im"] for v in actual["s"]], state, atol=1e-8, rtol=0)
        np.testing.assert_allclose([[v["re"]+1j*v["im"] for v in row] for row in actual["d"]["density"]], rho, atol=1e-8, rtol=0)
        np.testing.assert_allclose(actual["d"]["purity"], np.trace(rho@rho).real, atol=1e-8, rtol=0)
        eigenvalues = np.linalg.eigvalsh(rho)
        entropy = -sum(p*np.log2(p) for p in eigenvalues if p > 1e-14)
        np.testing.assert_allclose(actual["d"]["entropy"], entropy, atol=1e-8, rtol=0)
