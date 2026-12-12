"""Small oracle algorithms and superdense coding."""
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

def dense(message):
    if message not in ("00","01","10","11"):
        raise ValueError("expected two bits")
    qc=QuantumCircuit(2,2)
    qc.h(0)
    qc.cx(0,1)
    if message[0]=="1": qc.z(0)
    if message[1]=="1": qc.x(0)
    qc.cx(0,1)
    qc.h(0)
    qc.measure(0,1)
    qc.measure(1,0)
    return qc

def oracle(secret, offset=0):
    if not 1<=len(secret)<=8 or set(secret)-{"0","1"} or offset not in (0,1):
        raise ValueError("expected 1-8 bits and binary offset")
    n=len(secret)
    qc=QuantumCircuit(n+1)
    for i,b in enumerate(reversed(secret)):
        if b=="1": qc.cx(i,n)
    if offset: qc.x(n)
    return qc

def phase_query(secret, offset=0):
    u=oracle(secret,offset)
    n=len(secret)
    qc=QuantumCircuit(n+1,n)
    qc.x(n)
    qc.h(range(n+1))
    qc.compose(u,inplace=True)
    qc.h(range(n))
    qc.measure(range(n),range(n))
    return qc

def classical_bv(secret):
    # Query f(x)=s dot x mod 2 on basis inputs.
    oracle_value=lambda x: sum(int(a)*int(b) for a,b in zip(secret,x))%2
    n=len(secret)
    return "".join(str(oracle_value("0"*i+"1"+"0"*(n-i-1))) for i in range(n)),n

def classical_dj(secret,offset=0):
    n=len(secret)
    values=set()
    for i in range(2**n):
        x=format(i,f"0{n}b")
        values.add((sum(int(a)*int(b) for a,b in zip(secret,x))+offset)%2)
        if len(values)==2: return "balanced",i+1
    return "constant",2**n

def simulate(qc,shots=256,seed=42):
    if shots<=0 or not 0<=seed<2**32: raise ValueError("invalid shots or seed")
    backend=AerSimulator()
    compiled=transpile(qc,backend,optimization_level=0,seed_transpiler=seed)
    counts=backend.run(compiled,shots=shots,seed_simulator=seed).result().get_counts()
    return {"counts":dict(counts),"depth":compiled.depth(),
            "two_qubit_gates":sum(len(i.qubits)==2 for i in compiled.data if i.operation.name!="barrier"),
            "shots":shots,"seed":seed}
