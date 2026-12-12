import numpy as np
import pytest
from qc.experiments.qml import dataset,quantum,classical,run

def test_dataset():
    (x,y),(t,yt)=dataset(42)
    assert x.shape==(48,2) and t.shape==(128,2)
    assert np.array_equal(y,(x[:,0]*x[:,1]>0))
    assert not set(map(tuple,x)) & set(map(tuple,t))
    assert np.array_equal(dataset(42)[1][0],t)

@pytest.mark.parametrize("model",[quantum,classical])
def test_probability(model):
    assert 0<model([.3,-.4],[0,0,0,0])<1

def test_budget():
    rows=run(42,20)
    assert len(rows)==2
    for r in rows:
        assert 0<=r["test_accuracy"]<=1
        assert np.isfinite(r["test_loss"])
        assert r["evaluations"]<=20
        assert r["parameters"]==4
