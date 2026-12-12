"""Single-qubit state preparation and Bloch coordinates."""
import argparse
import json
from pathlib import Path
import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

def analyze(theta, phi):
    if not np.isfinite([theta, phi]).all():
        raise ValueError("angles must be finite")
    qc = QuantumCircuit(1)
    qc.ry(theta, 0)
    qc.rz(phi, 0)
    a, b = Statevector.from_instruction(qc).data
    xyz = [2*np.real(a.conjugate()*b), 2*np.imag(a.conjugate()*b), abs(a)**2-abs(b)**2]
    return {"source":"ideal statevector simulation", "theta":theta, "phi":phi,
            "bloch":[float(x) for x in xyz], "probabilities":[float(abs(a)**2),float(abs(b)**2)]}

def plot(result, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    u,v = np.meshgrid(np.linspace(0,2*np.pi,40),np.linspace(0,np.pi,24))
    fig = plt.figure()
    ax = fig.add_subplot(projection="3d")
    ax.plot_wireframe(np.cos(u)*np.sin(v),np.sin(u)*np.sin(v),np.cos(v),alpha=.15)
    ax.quiver(0,0,0,*result["bloch"],color="purple",arrow_length_ratio=.15)
    ax.set(xlim=(-1,1),ylim=(-1,1),zlim=(-1,1),xlabel="X",ylabel="Y",zlabel="Z",title="Ideal qubit state")
    ax.set_box_aspect((1,1,1))
    fig.savefig(path)
    plt.close(fig)

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--theta",type=float,default=np.pi/2)
    p.add_argument("--phi",type=float,default=0.)
    p.add_argument("--output",type=Path,default=Path("results/qubit.json"))
    a=p.parse_args()
    r=analyze(a.theta,a.phi)
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(r,indent=2))
    plot(r,a.output.with_suffix(".png"))

if __name__=="__main__":
    main()
