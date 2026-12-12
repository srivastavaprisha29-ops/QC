# QC — Implementation Plan

**Status:** Planned. This is an implementation contract, not a statement that features are complete.

## Engineering approach

Execute one coherent vertical slice at a time: math/reference → circuit → simulator → tests → metrics → documented report. Do non-manual work first; flag access/hardware decisions separately. Never report a milestone complete without evidence.

## Phase 0 — Repository and tooling

**Deliverables**
- Installable Python project with `pyproject.toml` and `src/qc`
- Compatible, pinned/tested versions for Qiskit, Aer, NumPy, plotting, and pytest
- Lint, formatting, unit tests, and GitHub Actions CI
- Experiment config schema, structured results schema, logging and seed handling
- `.gitignore` for environments, caches, and generated heavy artifacts

**Gate:** Clean checkout installs; CI passes; documented example command runs locally.

## Phase 1 — Quantum foundations / v0.1.0

**Deliverables**
- NumPy reference model for \(|0\rangle\), \(|1\rangle\), \(|+\rangle\), X, H, Z, CNOT, tensor product
- Qiskit circuits for basic gates and Bell state
- Ideal statevector and finite-shot measurement paths
- Bloch-sphere/state-probability visualization
- Unit tests: normalization, unitary gates, Bell state probabilities and correlations, shot-tolerance checks
- `experiments/configs/bell.yaml` and a CLI producing machine-readable summaries and a graph

**Gate:** Mathematical reference matches ideal simulator within numerical tolerance; repeated finite-shot runs are statistically consistent with expected probabilities; CI green; reproduction documented.

## Phase 2 — Protocols and algorithms / v0.2.0

**Deliverables**
- Quantum teleportation with classical feed-forward and end-state validation
- Superdense coding with exhaustive message tests
- Deutsch–Jozsa and Bernstein–Vazirani circuits with reference oracles
- Small Grover search, with search-space size and iteration rules documented
- Benchmark harness: repetitions, shots, wall-clock timing, depth, two-qubit gate count

**Gate:** Exhaustive correctness tests for small inputs pass; figures and raw result manifests reproduce.

## Phase 3 — Noise and compilation / v0.3.0

**Deliverables**
- Parameterized ideal/noisy experiments for depolarizing, phase damping, and readout noise
- Multiple seeds, confidence intervals, distribution-distance measurements
- Transpilation level and connectivity experiments; gate/depth comparisons
- Resource and fidelity tradeoff graphs

**Gate:** Noise-free limit reproduces baseline; increasing noise trends are analyzed without presuming universal monotonic behavior; uncertainty is reported; deterministic configurations reproduce.

## Phase 4 — Exploratory quantum ML / v0.4.0

**Deliverables**
- Small clearly scoped synthetic/classical dataset and declared splits
- Variational quantum circuit, optimizer, training curve diagnostics
- Strong comparable classical toy baseline under stated compute and tuning budgets
- Ablations for circuit depth, shots, optimizer, initialization, and noise
- Discussion of limitations and negative results

**Gate:** Repeated seeds, no data leakage, matched comparison assumptions and full experiment protocol; no quantum-advantage claim.

## Phase 5 — Optional device validation

Use public quantum hardware only when access is available and experiment budgets are approved. Do not block core local work.

**Gate:** Job IDs, backend metadata, execution timestamps, shot budgets, calibration context and clearly qualified results.

## Prioritized implementation queue

| Priority | Work item | Proof of completion |
|---|---|---|
| P0 | Python package + CI | Tests run green from clean checkout |
| P0 | Reference gate math | Numerical correctness tests |
| P0 | Bell circuit simulator | Measured distribution with uncertainty |
| P0 | Results manifest + reproducible CLI | Same config reproduces result within documented tolerance |
| P1 | Protocols | Teleportation/dense coding acceptance tests |
| P1 | Classical algorithm references | Exhaustive small-input comparisons |
| P1 | Noise and transpilation metrics | Repeatable comparative report |
| P2 | Variational experiment | Matched, multi-seed baseline study |
| Optional | Hardware experiment | Verifiable device job provenance |

## Immediate next implementation batch

1. Add packaging, dependency constraints and continuous integration.
2. Implement `src/qc/circuits/bell.py` and `src/qc/analysis/measurement.py`.
3. Add unit tests for ideal Bell state and finite-shot distributions.
4. Create `python -m qc.experiments.bell` that accepts a seed and shots, writes JSON summary, and optionally saves a plot.
5. Run tests, fix failures, record actual logs, and update README checkboxes only for verified tasks.

## Manual-intervention register

- **Not required now:** Paid quantum hardware or quantum cloud credentials; local simulators suffice.
- **Later / optional:** Choose hardware provider, approve any spend, and supply credentials securely if device runs are desired.
- **Before public licensing:** Select license; no license is assumed.
- **Before research claims:** Review experimental methodology and verify citations and evidence.

## Definition of “Next implementation”

On each request: inspect current repository and CI → select highest-impact incomplete milestone → implement a complete coherent slice → integrate tests → verify actual results → update documentation and status → disclose unresolved blockers and any genuinely necessary manual steps. A blocker in one workstream does not halt independent work. Never describe planning, queued CI, or unrun experiments as completed engineering.
