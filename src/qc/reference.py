import numpy as np

X = np.array([[0, 1], [1, 0]], dtype=complex)
Z = np.diag([1, -1]).astype(complex)
H = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)
CNOT = np.array([[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]], dtype=complex)

def bell_reference():
    """Big-endian mathematical basis; Bell state is endian invariant."""
    return CNOT @ np.kron(H, np.eye(2)) @ np.array([1,0,0,0])
