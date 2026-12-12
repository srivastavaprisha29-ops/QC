import pytest
from qc.experiments.search_fourier import grover,fourier_error
from qc.experiments.algorithms import simulate
from qc.experiments.noise import run

@pytest.mark.parametrize("marked",["00","01","10","11","101","0101","10101"])
def test_grover(marked):
    qc,k=grover(marked)
    r=simulate(qc,1024)
    assert k>=1
    assert r["counts"].get(marked,0)/1024>.85

@pytest.mark.parametrize("n",range(1,7))
def test_qft(n):
    assert fourier_error(n)<1e-12

@pytest.mark.parametrize("kind",["depolarizing","phase","readout"])
def test_zero_noise(kind):
    r=run(kind,0,256)
    assert r["premeasurement_fidelity"]==pytest.approx(1,abs=1e-9)
    assert r["counts"]["01"]==r["counts"]["10"]==0

def test_depolarizing():
    assert run("depolarizing",.4,256)["premeasurement_fidelity"]==pytest.approx(.7,abs=1e-9)

def test_readout():
    r=run("readout",.3,2048)
    assert r["premeasurement_fidelity"]==pytest.approx(1,abs=1e-9)
    assert r["total_variation"]>.3

def test_phase():
    assert run("phase",1,256)["premeasurement_fidelity"]==pytest.approx(.5,abs=1e-9)
