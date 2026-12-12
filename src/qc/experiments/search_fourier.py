"""Small Grover search and explicit quantum Fourier transform."""
import math
import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator

def grover(marked):
    if not 2<=len(marked)<=6 or set(marked)-{"0","1"}:
        raise ValueError("expected 2-6 binary digits")
    n=len(marked)
    iterations=round(math.pi/(4*math.asin(1/math.sqrt(2**n)))-.5)
    qc=QuantumCircuit(n,n)
    qc.h(range(n))
    def flip():
        qc.h(n-1)
        qc.mcx(list(range(n-1)),n-1)
        qc.h(n-1)
    zeros=[i for i,b in enumerate(reversed(marked)) if b=="0"]
    for _ in range(iterations):
        for i in zeros: qc.x(i)
        flip()
        for i in zeros: qc.x(i)
        qc.h(range(n))
        qc.x(range(n))
        flip()
        qc.x(range(n))
        qc.h(range(n))
    qc.measure(range(n),range(n))
    return qc,iterations

def qft(n):
    if not 1<=n<=6: raise ValueError("expected 1-6 qubits")
    qc=QuantumCircuit(n)
    for j in reversed(range(n)):
        qc.h(j)
        for k in reversed(range(j)):
            qc.cp(math.pi/2**(j-k),j,k)
    for j in range(n//2): qc.swap(j,n-j-1)
    return qc

def fourier_error(n):
    size=2**n
    a=np.arange(size)
    expected=np.exp(2j*np.pi*np.outer(a,a)/size)/np.sqrt(size)
    return float(np.max(np.abs(Operator(qft(n)).data-expected)))
