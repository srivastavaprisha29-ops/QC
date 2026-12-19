# QC — Quantum Computing Laboratory

> A reproducible experimental laboratory for quantum computing: from quantum states and circuits to algorithms, noise analysis, and research-grade benchmarking.

**Status:** Initial research scaffold · No experimental results claimed yet  
**Maintainer:** [Prisha Shrivastava](https://github.com/srivastavaprisha29-ops)  
**Repository:** https://github.com/srivastavaprisha29-ops/QC

## Mission

QC is an experimental workspace for learning, implementing, validating, and comparing quantum-computing methods with scientific rigor. The laboratory starts with mathematical baselines and local simulation. Later tracks investigate algorithms, noise resilience, and selected quantum-machine-learning questions. Hardware experiments are optional, and must be clearly distinguished from simulator results.

### Research questions

1. How closely do finite-shot quantum circuit measurements match analytical predictions?
2. How do depolarizing, readout, and coherent noise change the fidelity and output distributions of small circuits?
3. How do circuit depth, two-qubit gate count, and transpilation choices influence estimated and observed performance?
4. In which carefully constrained toy tasks, if any, do variational or quantum ML models compare favorably with classical baselines under matched budgets?

**Not a claim of quantum advantage.** Any performance claim requires a specified problem, comparable classical baseline, computational budget, uncertainty, and reproducible evidence.

## Lab architecture

```mermaid
flowchart LR
  A[Mathematical reference] --> B[Quantum circuit]
  B --> C[Ideal statevector simulator]
  B --> D[Finite-shot simulator]
  B --> E[Noisy simulator]
  B -. optional .-> F[Quantum hardware]
  C --> G[Validation & metrics]
  D --> G
  E --> G
  F --> G
  G --> H[Figures & experiment report]
```

## Workstreams

| Track | Experiments | Validation evidence |
|---|---|---|
| 01 · Foundations | Qubit states, X/H/Z gates, Bell states, measurement, Bloch sphere | Normalization, unitarity, reference probabilities |
| 02 · Protocols | Superposition, entanglement, quantum teleportation, superdense coding | Exact outcomes, state fidelity, classical communication checks |
| 03 · Algorithms | Deutsch–Jozsa, Bernstein–Vazirani, Grover on small search spaces, quantum Fourier transform | Correctness against exhaustive classical references |
| 04 · Noise and compilation | Depolarizing, phase damping, measurement noise, transpilation | Ideal-versus-noisy comparisons, circuit cost and confidence intervals |
| 05 · Exploratory research | Small variational circuits, optimization sensitivity, toy quantum ML | Matched classical baselines, repeated seeds and transparent limitations |

The listed simulator experiments are implemented and have passed regression CI; hardware execution remains optional and unverified.

## Core mathematics

For a pure qubit state,

\[
|\psi\rangle = \alpha|0\rangle + \beta|1\rangle,
\qquad |\alpha|^2 + |\beta|^2 = 1.
\]

Measurement probabilities in the computational basis are \(P(0)=|\alpha|^2\) and \(P(1)=|\beta|^2\).

A single-qubit gate is a unitary matrix satisfying \(U^\dagger U=I\).

For a finite-shot experiment with \(N\) measurements and \(k\) occurrences of an outcome, the estimated probability is \(\hat p=k/N\), with approximate standard error \(\sqrt{\hat p(1-\hat p)/N}\). Use appropriate binomial confidence intervals for reporting, especially near 0 or 1.

For a target pure state \(|\psi\rangle\) and experimental density operator \(\rho\), state fidelity is \(F=\langle\psi|\rho|\psi\rangle\). Fidelity estimation requires access to suitable state information or measurements; counts in one basis alone are not a general fidelity measurement.

## Proposed repository structure

```text
QC/
├── README.md
├── IMPLEMENTATION_PLAN.md
├── pyproject.toml
├── src/qc/
│   ├── circuits/
│   ├── protocols/
│   ├── algorithms/
│   ├── noise/
│   ├── analysis/
│   └── experiments/
├── notebooks/
├── experiments/configs/
├── tests/
├── docs/
├── results/             # generated, reproducible; no invented data
└── .github/workflows/
```

The directories above are a **target structure**; presence here does not imply that they already exist.

## Environment and reproducibility (planned)

- Python 3.11+ with a pinned, tested dependency set.
- Qiskit for circuit construction; Qiskit Aer for local statevector, finite-shot, and noise simulations where compatible.
- NumPy, SciPy, pandas, matplotlib, pytest, and a lint/format checker.
- Capture library versions, simulator/backend, circuit definition, transpilation options, random seeds, shots, and noise settings for each run.
- Separate checked-in experiment configurations and aggregate summaries from large generated outputs.
- Hardware runs must record job ID, backend, calibration/context, timing, and cost where available.

When packaging is implemented, the project will provide commands like:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
pytest -q
```

These installation and test commands have passed GitHub Actions validation.

## Acceptance criteria

### v0.1.0 · Foundations

- [ ] Installable Python package with locked/tested toolchain and CI
- [ ] Bell-state circuit with analytically expected output distribution
- [ ] Ideal and finite-shot measurement experiments
- [ ] Deterministic tests for gates and reference states
- [ ] Reproducible command that produces a small result summary and figure
- [ ] Documentation distinguishes prediction, simulation, and actual hardware measurement

### v0.2.0 · Protocols and algorithms

- [ ] Teleportation and superdense-coding tests
- [ ] At least two small algorithm benchmarks against exhaustive classical references
- [ ] Benchmarks report shots, uncertainty, depth, two-qubit gate count, and runtime

### v0.3.0 · Noise and research readiness

- [ ] Parameterized noise experiments
- [ ] Multiple seeds and confidence intervals
- [ ] Circuit compilation comparisons
- [ ] Reproducible experiment manifests and report templates

### v0.4.0 · Exploratory variational experiments

- [ ] Pre-registered toy task and classical baseline
- [ ] Variational circuit, optimizer sensitivity, ablations
- [ ] Clear reporting of negative and inconclusive outcomes

## Scientific standards

1. Do not claim quantum advantage without the necessary evidence.
2. No fabricated measurements, citations, benchmarks, or hardware executions.
3. State assumptions and distinguish theoretical, simulated, and device-based results.
4. Each experiment must be rerunnable from recorded settings.
5. Each numerical claim must link to code, data, figure, and evaluation method.
6. Prefer a few fully validated experiments to many superficial notebooks.

## Roadmap

See [IMPLEMENTATION_PLAN.md](IMPLEMENTATION_PLAN.md) for milestones, deliverables, test gates, and release criteria.

## References and further reading

- [Qiskit documentation](https://docs.quantum.ibm.com/)
- [IBM Quantum Learning](https://quantum.cloud.ibm.com/learning)
- [Qiskit Aer](https://qiskit.github.io/qiskit-aer/)
- Nielsen & Chuang, *Quantum Computation and Quantum Information* (textbook)

## License

Licensed under the [MIT License](LICENSE).

## Interactive laboratory and reproducibility

The browser laboratory lives in `web/`. Run `python -m http.server 8000 --directory web` locally. It supports 1–6 qubits, gate editing by insertion/undo, exact statevectors, reduced Bloch vectors and synthetic readout errors. Install Python dependencies with `pip install -e '.[dev]'` and run `pytest -q`; browser engine tests use `node --test web/engine.test.mjs`. Browser acceptance uses `npm install --no-save --package-lock=false @playwright/test@1.51.1`, `npx playwright install chromium`, then `npx playwright test`. The Pages workflow regenerates experiment JSON and publishes it with the site after validation. Select GitHub Actions as the Pages source if not already configured. Deployment is not assumed successful until the workflow passes. No physical hardware or quantum advantage claims.
