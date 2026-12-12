"""Two-qubit variational ground-state experiment with exact classical reference."""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, SparsePauliOp

HAMILTONIAN=SparsePauliOp.from_list([("ZI",-.7),("IZ",-.7),("XX",.5),("ZZ",.2)])

def ansatz(params):
    qc=QuantumCircuit(2)
    qc.ry(float(params[0]),0)
    qc.ry(float(params[1]),1)
    qc.cx(0,1)
    qc.ry(float(params[2]),0)
    qc.ry(float(params[3]),1)
    return qc

def energy(params):
    return float(Statevector.from_instruction(ansatz(params)).expectation_value(HAMILTONIAN).real)

def run(seed=42,method="BFGS",maxiter=200):
    rng=np.random.default_rng(seed)
    trace=[]
    def objective(p):
        e=energy(p)
        trace.append(e)
        return e
    result=minimize(objective,rng.uniform(-np.pi,np.pi,4),method=method,options={"maxiter":maxiter})
    exact=float(np.linalg.eigvalsh(HAMILTONIAN.to_matrix())[0])
    return {"seed":seed,"method":method,"maxiter":maxiter,"energy":float(result.fun),
        "exact_ground_energy":exact,"gap":float(result.fun-exact),"evaluations":int(result.nfev),
        "optimizer_success":bool(result.success),"message":str(result.message),
        "parameters":result.x.tolist(),"trace":trace}

if __name__=="__main__":
    p=Path("results/variational.json")
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps({"source":"exact local statevector expectations",
        "hamiltonian":[["ZI",-.7],["IZ",-.7],["XX",.5],["ZZ",.2]],
        "rows":[run(s,m) for s in (42,123,456) for m in ("BFGS","COBYLA")]},indent=2))
