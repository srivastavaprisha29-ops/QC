"""Bell-state noise sweep with exact density-matrix fidelity and shot counts."""
import argparse
import json
from pathlib import Path
from importlib.metadata import version
from qiskit import transpile
from qiskit.quantum_info import Statevector, DensityMatrix, state_fidelity
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error, phase_damping_error, ReadoutError
from qc.experiments.bell import circuit, wilson

def run(kind,p,shots=1024,seed=42):
    if not 0<=p<=1 or shots<=0 or not 0<=seed<2**32:
        raise ValueError("invalid probability, shots or seed")
    model=NoiseModel()
    if kind=="depolarizing":
        model.add_all_qubit_quantum_error(depolarizing_error(p,2),["cx"])
    elif kind=="phase":
        model.add_all_qubit_quantum_error(phase_damping_error(p),["h"])
    elif kind=="readout":
        model.add_all_qubit_readout_error(ReadoutError([[1-p,p],[p,1-p]]))
    else: raise ValueError("unknown noise model")
    qc=circuit()
    target=Statevector.from_instruction(qc)
    qc.save_density_matrix(label="rho")
    qc.measure_all()
    backend=AerSimulator(method="density_matrix",noise_model=model)
    compiled=transpile(qc,backend,optimization_level=0,seed_transpiler=seed)
    result=backend.run(compiled,shots=shots,seed_simulator=seed).result()
    counts=result.get_counts()
    rho=DensityMatrix(result.data(0)["rho"])
    keys=("00","01","10","11")
    ideal={"00":.5,"01":0,"10":0,"11":.5}
    return {"kind":kind,"p":p,"shots":shots,"seed":seed,
        "premeasurement_fidelity":float(state_fidelity(target,rho)),
        "counts":{k:counts.get(k,0) for k in keys},
        "intervals_95_marginal":{k:wilson(counts.get(k,0),shots) for k in keys},
        "total_variation":sum(abs(counts.get(k,0)/shots-ideal[k]) for k in keys)/2}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path,default=Path("results/noise.json"))
    a=parser.parse_args()
    rows=[run(k,p,1024,s) for k in ("depolarizing","phase","readout") for p in (0,.05,.15,.3) for s in (42,123,456)]
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps({"source":"local synthetic noise simulation","versions":{k:version(k) for k in ("qiskit","qiskit-aer","numpy")},"rows":rows},indent=2))
if __name__=="__main__": main()
