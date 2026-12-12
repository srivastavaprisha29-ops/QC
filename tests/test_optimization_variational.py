import numpy as np
import pytest
from qc.experiments.optimization import run as compile_run
from qc.experiments.variational import run,energy,HAMILTONIAN

def test_compilation():
    rows=compile_run()["rows"]
    assert len(rows)==36
    assert all(r["equivalent"] and r["cx"]>=0 and r["depth"]>0 for r in rows)

def test_energy_reference():
    assert energy([0,0,0,0])==pytest.approx(-1.2)

@pytest.mark.parametrize("seed",[42,123,456])
def test_variational(seed):
    r=run(seed)
    assert r["gap"]>=-1e-9
    assert r["gap"]<1e-5
    assert r["evaluations"]==len(r["trace"])
