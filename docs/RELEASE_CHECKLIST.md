# Simulator release acceptance

Scope: local Python experiments and static browser lab, not hardware execution.

- [x] Regression CI passed at 97a351f (run 49167649791); subsequent dashboard and deployment checks require fresh CI.
- [ ] Pages deployment succeeds for the same validated revision.
- [ ] Public site loads, presets work and all five experiment JSON datasets are available.
- [ ] Research summary and experiment JSON downloads work.
- [ ] Owner selects license before representing the project as open source.
- [ ] Publish initial simulator release after gates pass.

Known limits: browser supports up to six qubits, synthetic independent readout errors, fixed algorithm presets and projected Bloch vectors. QML is exploratory synthetic XOR. Hardware integration and publication-quality research are outside this initial simulator release. No quantum advantage claims.

Deployment run 49167827177 failed at configure-pages (site not found). Owner must select GitHub Actions in Settings > Pages, then run QC Pages manually on main. The new workflow verifies public HTML and all five JSON datasets after deployment.
