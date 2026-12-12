"""Compare transpilation under a fixed synthetic line topology."""
import json
from pathlib import Path
from qiskit import transpile
from qiskit.transpiler import CouplingMap
from qiskit.quantum_info import Operator
from qc.experiments.search_fourier import qft

def run():
    rows=[]
    for n in (3,4,5):
        original=qft(n)
        for level in range(4):
            for seed in (42,123,456):
                compiled=transpile(original,basis_gates=["rz","sx","x","cx"],
                    coupling_map=CouplingMap.from_line(n),optimization_level=level,seed_transpiler=seed)
                rows.append({"qubits":n,"level":level,"seed":seed,"depth":compiled.depth(),
                    "cx":compiled.count_ops().get("cx",0),
                    "equivalent":bool(Operator.from_circuit(compiled).equiv(Operator(original)))})
    return {"source":"synthetic line topology; no hardware calibration","rows":rows}

if __name__=="__main__":
    p=Path("results/optimization.json")
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(run(),indent=2))
