import numpy as np
import pytest
from qc.experiments.qubit import analyze
from qc.experiments.teleport import run

@pytest.mark.parametrize("theta,phi,expected",[(0,0,[0,0,1]),(np.pi,0,[0,0,-1]),(np.pi/2,0,[1,0,0]),(np.pi/2,np.pi/2,[0,1,0]),(.7,1.2,[np.sin(.7)*np.cos(1.2),np.sin(.7)*np.sin(1.2),np.cos(.7)])])
def test_bloch(theta,phi,expected):
    r=analyze(theta,phi)
    np.testing.assert_allclose(r["bloch"],expected,atol=1e-12)
    assert sum(r["probabilities"])==pytest.approx(1)

@pytest.mark.parametrize("theta,phi",[(0,0),(np.pi,0),(np.pi/2,0),(np.pi/2,np.pi/2),(.7,1.2)])
def test_teleport(theta,phi):
    r=run(theta,phi,shots=256)
    assert r["fidelity"]==pytest.approx(1,abs=1e-9)
    assert sum(r["classical_counts"].values())==256
    assert set(r["classical_counts"])=={"00","01","10","11"}
