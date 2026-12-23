# Supply Chain Optimizer · quality review

**READY FOR OWNER REVIEW** · 2026-12-21 · Windows x64, CPython 3.11.16. Independent source copy, one freshly installed project environment and a fresh notebook kernel. No Git revision was created. Linux execution was outside the observed environment.

| Check | Expected | Observed | Status | Evidence |
|---|---|---|---|---|
| installation | Install from pinned development requirements | pip install -r requirements-dev.txt | PASS | requirements-dev.txt |
| dependencies | Compatible installation | python -m pip check | PASS | No broken requirements found |
| syntax | Compilable Python | python -m compileall -q app.py src data tests | PASS | Source tree |
| pytest | Project-specific assertions pass | 6 passed in 1.78s | PASS | tests/ |
| ruff | Clean static checks | python -m ruff check . | PASS | Source and notebook |
| notebook | Generation through guided evaluation executes | Fresh kernel executed exploratory_analysis.ipynb | PASS | notebooks/verify.py |
| results | Fixed-sample comparison | Seed 42, scale 1; current and guided settings below | PASS | src/model.py |
| launch | Local service responds | http://127.0.0.1:8515 | PASS | Streamlit health endpoint |
| desktop | 1440 × 900 workflow and modal | All stages; Escape, focus return, close control and page width | PASS | assets/screenshots/dashboard-desktop.png |
| mobile | 390 × 844 workflow and modal | All stages; Escape, focus return, close control and page width | PASS | assets/screenshots/dashboard-mobile.png |
| server_log | No uncaught application error | Inspected server output | PASS | Isolated launch |

## Numerical audit

The hand-solvable network ships three units at $2 and five at $5. Both solvers return $31. For the seed-42 outage, independent sums over both legs and unmet units reproduce $8,266 freight and $3,600 shortage penalty within 1e-6. The all-offline test leaves the entire order unmet.

```text
120 generated rows
Normal operations
The optimized plan fills 100.0% of demand for $8,591 in freight and $0 in shortage penalties. W1 handles the most units before the outage.
              Fill (%)  Freight ($)  Shortage penalty ($)
Minimum cost     100.0       8591.0                   0.0
Greedy           100.0       9051.0                   0.0
Busiest offline
The optimized plan fills 92.1% of demand for $8,266 in freight and $3,600 in shortage penalties. W1 handles the most units before the outage.
              Fill (%)  Freight ($)  Shortage penalty ($)
Minimum cost   92.0844       8266.0                3600.0
Greedy         92.0844       9128.0                3600.0
```

## Interaction and repository review

AppTest changes the seed, decision and detail selection, visits every stage, then verifies the restored default KPIs. Export tests compare selected keys and values after a CSV round trip and parse the JSON settings. Browser checks use reduced motion and verify page width at each stage. The source copy runs without neighboring projects, credentials or downloaded runtime data. Local documentation and screenshot links are relative.

## Findings

No blocking failure remains in the executed checks.

The earlier cross-project placeholder tests and results are superseded. Remaining modeling limits: One-period demand is known. Fixed costs, truck sizes, inventory carryover and lead times are outside the model.

## Browser downloads and boundaries

Chromium changed the decision to **Busiest offline** and selected **W1**. The downloaded JSON reproduced the three displayed metrics (92.1, 8,266.0, 3,600.0). All 24 downloaded CSV rows matched a fresh calculation, including column values, ordering and IDs. Reset restored the original three values and the All selection.

Scale 0.5 with seed 0 generated 60 records. Scale 2 with seed 99999 generated 240. The most stressful decision option ran at both ends of the numerical control. The output contained 60 and 240 detail rows respectively.

## Reproduction

Windows 11 build 26300, AMD64. Run these commands from this project’s root using its installed environment. The clean-source audit used the same interpreter against a temporary copy.

```powershell
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m ruff check .
.\.venv\Scripts\python.exe notebooks/verify.py
.\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1 --server.port 8515
```

All relative Markdown file links and the three PNG dimensions were verified. The application disables Streamlit usage telemetry in its local config. Desktop and mobile denote Chromium viewport sizes. Native mobile devices, screen readers and Linux were outside the test matrix.
