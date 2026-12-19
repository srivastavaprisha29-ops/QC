# Simulator release acceptance

Scope: local Python experiments and static browser lab, not hardware execution.

- [x] Full regression including dashboard and downloads passed at b6d6941 (run 49607804466).
- [ ] Pages deployment succeeds for the same validated revision.
- [ ] Public site loads, presets work and all five experiment JSON datasets are available.
- [x] Research summary and experiment JSON downloads passed local browser acceptance.
- [x] Owner approved MIT license; LICENSE committed.
- [ ] Publish initial simulator release after gates pass.

Known limits: browser supports up to six qubits, synthetic independent readout errors, fixed algorithm presets and projected Bloch vectors. QML is exploratory synthetic XOR. Hardware integration and publication-quality research are outside this initial simulator release. No quantum advantage claims.

Deployment run 49167827177 failed at configure-pages (site not found). Owner must select GitHub Actions in Settings > Pages, then run QC Pages manually on main. The new workflow verifies public HTML and all five JSON datasets after deployment.

Run 49608087487 again passed build and browser tests but failed at configure-pages. The deployment workflow now retains a downloadable validated static-site artifact before attempting Pages configuration; fresh execution required to verify artifact availability.

## Validated release candidate

Revision `1142575c74c514c34702865c926020821f9b4d7e` passed full CI (49648616790). Deployment run 49648903164 successfully uploaded artifact 16931222572 before failing at Pages configuration. Download the artifact from the run, extract it, and serve the extracted directory containing index.html with `python -m http.server 8000`; open http://localhost:8000. Artifact expires 2027-03-15. This is a tested build, not a published release. MIT license subsequently approved and committed. Public deployment and live checks remain outstanding.

Pages source changed to GitHub Actions by owner; deployment run 49970225047 retriggered. Live acceptance remains pending.
