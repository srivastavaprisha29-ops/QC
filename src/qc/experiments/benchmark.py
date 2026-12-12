"""Reproducible ideal-simulator benchmark; query counts are not speedup claims."""
import argparse
import json
from pathlib import Path
from importlib.metadata import version
from time import perf_counter
from qc.experiments.algorithms import phase_query, simulate, classical_bv, classical_dj

def run(shots=256,seed=42):
    rows=[]
    for secret in ("0","1","00","01","10","11","0000","1011","1111"):
        for algorithm in ("bv","dj"):
            start=perf_counter()
            result=simulate(phase_query(secret),shots,seed)
            elapsed=perf_counter()-start
            expected,queries=(classical_bv(secret) if algorithm=="bv" else classical_dj(secret))
            success=sum(v for k,v in result["counts"].items() if
                (k==expected if algorithm=="bv" else ("constant" if int(k,2)==0 else "balanced")==expected))
            rows.append({"algorithm":algorithm,"secret":secret,"expected":expected,
                "classical_queries":queries,"quantum_queries_per_shot":1,
                "success_rate":success/shots,"simulation_seconds":elapsed,**result})
    return {"source":"ideal local simulation","oracle_family":"affine Boolean functions only",
        "versions":{p:version(p) for p in ("qiskit","qiskit-aer","numpy")},
        "timing_note":"includes compilation and simulation; not a hardware speedup comparison","rows":rows}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--shots",type=int,default=256)
    p.add_argument("--seed",type=int,default=42)
    p.add_argument("--output",type=Path,default=Path("results/algorithms.json"))
    a=p.parse_args()
    r=run(a.shots,a.seed)
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(r,indent=2)+"\n")
if __name__=="__main__": main()
