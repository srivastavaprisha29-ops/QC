"""Dynamic-circuit teleportation with measurement and classical feed-forward."""
import numpy as np
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit.quantum_info import Statevector, DensityMatrix, state_fidelity
from qiskit_aer import AerSimulator

def circuit(theta, phi):
    if not np.isfinite([theta,phi]).all():
        raise ValueError("angles must be finite")
    q=QuantumRegister(3,"q")
    c=ClassicalRegister(2,"m")
    qc=QuantumCircuit(q,c)
    qc.ry(theta,q[0])
    qc.rz(phi,q[0])
    qc.h(q[1])
    qc.cx(q[1],q[2])
    qc.cx(q[0],q[1])
    qc.h(q[0])
    qc.measure(q[0],c[0])
    qc.measure(q[1],c[1])
    with qc.if_test((c[1],1)):
        qc.x(q[2])
    with qc.if_test((c[0],1)):
        qc.z(q[2])
    qc.save_density_matrix([q[2]],label="receiver")
    return qc

def run(theta,phi,shots=1024,seed=42):
    if shots<=0 or not 0<=seed<2**32:
        raise ValueError("invalid shots or seed")
    target=QuantumCircuit(1)
    target.ry(theta,0)
    target.rz(phi,0)
    backend=AerSimulator(method="density_matrix")
    qc=transpile(circuit(theta,phi),backend,optimization_level=0,seed_transpiler=seed)
    result=backend.run(qc,shots=shots,seed_simulator=seed).result()
    rho=DensityMatrix(result.data(0)["receiver"])
    return {"source":"ideal dynamic-circuit simulation","shots":shots,"seed":seed,
            "theta":theta,"phi":phi,"fidelity":float(state_fidelity(Statevector.from_instruction(target),rho)),
            "classical_counts":dict(result.get_counts())}
