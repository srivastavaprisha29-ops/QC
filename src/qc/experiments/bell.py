import argparse
import json
import math
from pathlib import Path
from importlib.metadata import version

from qiskit import QuantumCircuit, transpile
from qiskit.quantum_info import Statevector
from qiskit_aer import AerSimulator

def circuit():
    qc = QuantumCircuit(2)
    qc.h(0)
    qc.cx(0, 1)
    return qc

def wilson(k, n):
    z = 1.959963984540054
    p = k / n
    d = 1 + z*z/n
    c = (p + z*z/(2*n))/d
    r = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n))/d
    return [max(0., c-r), min(1., c+r)]

def run(shots=4096, seed=42):
    if shots <= 0 or not 0 <= seed < 2**32:
        raise ValueError("positive shots and unsigned 32-bit seed required")
    qc = circuit()
    ideal = Statevector.from_instruction(qc).probabilities_dict()
    qc.measure_all()
    backend = AerSimulator()
    compiled = transpile(qc, backend, seed_transpiler=seed, optimization_level=0)
    counts = backend.run(compiled, shots=shots, seed_simulator=seed).result().get_counts()
    outcomes = ["00", "01", "10", "11"]
    return {
        "experiment": "bell", "source": "local ideal simulation",
        "shots": shots, "seed": seed, "optimization_level": 0,
        "versions": {p: version(p) for p in ("qiskit", "qiskit-aer", "numpy")},
        "backend": backend.name, "depth": compiled.depth(),
        "counts": {x: counts.get(x, 0) for x in outcomes},
        "ideal": {x: float(ideal.get(x, 0)) for x in outcomes},
        "intervals_95_marginal": {x: wilson(counts.get(x, 0), shots) for x in outcomes},
    }

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--shots", type=int, default=4096)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--output", type=Path, default=Path("results/bell.json"))
    p.add_argument("--plot", action="store_true")
    a = p.parse_args()
    result = run(a.shots, a.seed)
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps(result, indent=2) + "\n")
    if a.plot:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        keys = list(result["counts"])
        fig, ax = plt.subplots()
        ax.bar(keys, [result["counts"][k]/a.shots for k in keys], label="Simulated")
        ax.scatter(keys, [result["ideal"][k] for k in keys], label="Analytical circuit probability")
        ax.set(ylabel="Probability", ylim=(0, 1), title="Bell state — local simulation")
        ax.legend()
        fig.savefig(a.output.with_suffix(".png"))
        plt.close(fig)

if __name__ == "__main__":
    main()
