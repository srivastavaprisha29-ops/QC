import pytest
from qc.experiments.algorithms import dense,phase_query,simulate,classical_bv,classical_dj
from qc.experiments.benchmark import run

@pytest.mark.parametrize("message",["00","01","10","11"])
def test_dense(message):
    assert simulate(dense(message),32)["counts"]=={message:32}

@pytest.mark.parametrize("secret",[format(i,"03b") for i in range(8)])
@pytest.mark.parametrize("offset",[0,1])
def test_oracles(secret,offset):
    counts=simulate(phase_query(secret,offset),32)["counts"]
    assert counts=={secret:32}
    assert classical_bv(secret)==(secret,3)
    assert classical_dj(secret,offset)[0]==("constant" if secret=="000" else "balanced")

def test_benchmark():
    result=run(32)
    assert len(result["rows"])==18
    assert all(r["success_rate"]==1 for r in result["rows"])

def test_invalid():
    with pytest.raises(ValueError): phase_query("2")
