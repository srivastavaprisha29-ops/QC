import numpy as np
import pytest
from qiskit.quantum_info import Statevector
from qc.reference import X, Z, H, CNOT, bell_reference
from qc.experiments.bell import circuit, run, wilson

@pytest.mark.parametrize("gate", [X, Z, H, CNOT])
def test_unitary(gate):
    np.testing.assert_allclose(gate.conj().T @ gate, np.eye(len(gate)), atol=1e-12)

def test_reference():
    np.testing.assert_allclose(bell_reference(), [2**-.5,0,0,2**-.5], atol=1e-12)
    np.testing.assert_allclose(Statevector.from_instruction(circuit()).data, bell_reference(), atol=1e-12)

@pytest.mark.parametrize("seed", [42, 123, 456])
def test_shots(seed):
    r = run(4096, seed)
    assert sum(r["counts"].values()) == 4096
    assert r["counts"]["01"] == r["counts"]["10"] == 0
    assert abs(r["counts"]["00"]/4096 - .5) < .05

def test_reproducible():
    assert run(512, 42)["counts"] == run(512, 42)["counts"]

def test_invalid():
    with pytest.raises(ValueError):
        run(0)

def test_interval():
    lo, hi = wilson(50, 100)
    assert 0 < lo < .5 < hi < 1
