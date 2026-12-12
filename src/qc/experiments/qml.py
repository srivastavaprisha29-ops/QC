"""Toy XOR classification with matched parameter and objective evaluation budgets."""
import json
from pathlib import Path
from importlib.metadata import version
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, Pauli

def dataset(seed):
    rng=np.random.default_rng(seed)
    def sample(n):
        x=rng.uniform(-1,1,(n,2))
        y=(x[:,0]*x[:,1]>0).astype(int)
        return x,y
    return sample(48),sample(128)

def quantum(x,p):
    qc=QuantumCircuit(2)
    for j in range(2):
        qc.ry(float(np.pi*x[j]),j)
        qc.ry(float(p[j]),j)
    qc.cx(0,1)
    qc.ry(float(p[2]),1)
    z=Statevector.from_instruction(qc).expectation_value(Pauli("ZI")).real
    return expit(4*z+p[3])

def classical(x,p):
    return expit(p[0]*x[0]+p[1]*x[1]+p[2]*x[0]*x[1]+p[3])

def loss(y,prob):
    prob=np.clip(prob,1e-12,1-1e-12)
    return float(-np.mean(y*np.log(prob)+(1-y)*np.log1p(-prob)))

def run(seed=42,budget=80):
    if budget<10: raise ValueError("budget must be at least 10")
    (train,y),(test,yt)=dataset(seed)
    initial=np.random.default_rng(seed+1).normal(0,.2,4)
    rows=[]
    for name,model in (("quantum",quantum),("classical_interaction",classical)):
        trace=[]
        def objective(p):
            value=loss(y,np.array([model(x,p) for x in train]))
            trace.append(value)
            return value
        result=minimize(objective,initial.copy(),method="COBYLA",options={"maxiter":budget})
        prob=np.array([model(x,result.x) for x in test])
        rows.append({"model":name,"parameters":4,"seed":seed,"budget":budget,
            "evaluations":len(trace),"train_loss":float(result.fun),"test_loss":loss(yt,prob),
            "test_accuracy":float(np.mean((prob>=.5)==yt)),"trace":trace,
            "optimizer_success":bool(result.success),"message":str(result.message)})
    return rows

def report():
    rows=[r for seed in (42,123,456) for r in run(seed)]
    return {"source":"ideal statevector simulation and classical synthetic XOR baseline",
        "versions":{p:version(p) for p in ("numpy","scipy","qiskit")},
        "train_size":48,"test_size":128,"rows":rows,
        "limitations":"Equal parameter and objective evaluation caps, not equal runtime or physical resource costs. Three seeds are exploratory."}

if __name__=="__main__":
    p=Path("results/qml.json")
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(report(),indent=2))
