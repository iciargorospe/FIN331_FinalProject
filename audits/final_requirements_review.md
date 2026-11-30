# Final Requirements Review (November 30, 2026)

**Scope:** Requirements-focused review against the professor's `00_FINAL_PROJECT_DESCRIPTION` notebook, with repository evidence from `main` and corrections merged via [PR #11](https://github.com/iciargorospe/FIN331_FinalProject/pull/11). This is not a substitute for a fresh clean-environment rerun or an independent statistical audit.

## Required deliverables

| Requirement | Status | Evidence / next step |
|---|---|---|
| Final proposal (HW8) | Present | `PROPOSAL.md` contains question, target audience, data definition, sample rows, methodology, threats, and linked `images/dashboard_mockup.png`. Preserve as the historical proposal. |
| Public-facing website | Present | `index.html`, `styles.css`, `script.js`, `outputs/website_data.json` and https://iciargorospe.github.io/FIN331_FinalProject/. The website has question, methods, analysis, downloads, and interactive exploration. |
| Presentation | **Pending** | Add the final presentation file to this repository before submission. The instructor asks each teammate to contribute, a short demo, and a memorable research finding. |
| Team GitHub repo | Present | Code, outputs, docs and source files are in the same repository. |
| `README.md` | Updated on `main` via PR #11 | Corrected stale branch/prototype statements, made `main` the default reproduction source, linked website and repo, and documented validity threats. |
| One-command reproduction | **Source-order issue corrected; rerun pending** | `run_all.py` previously invoked `prepare_data.py` before the full-sample inputs existed and then read the obsolete prototype JSON. It now creates the prototype summary independently and prepares final website data after the full-sample outputs. Must rerun this revised version from a clean clone with OpenAP available. |
| `specs_tried.md` | Present | The log documents specifications, sensitivity analyses, and the rejected trading-difficulty data match. Historical entries should not be rewritten retroactively. |
| `STATUS.md` | Present | Includes checkpoint memos and subsequent progress; retain chronological history. |
| `audits/` | Present and updated | Original self-audit, instructor audits and responses are present. `05_audit_response.md` has a final B1 resolution update. |
| Reproducible numerical outputs | Evidence present; final verification pending | Eight downstream analyses have a documented offline reproduction path via `verify_offline.py`, and nine independent arithmetic checks are documented via `independent_hand_checks.py`. The updated pipeline itself has not yet been rerun. |
| Clean structure / file provenance | Mostly satisfied | Research scripts and figures/data are organized; `.gitignore` added for generated raw panel and local environment files. The compressed panel is intentionally retained for auditability. |
| Checkpoint pull requests | Historical record present | PR #1 (CP1), #2 (CP2), #6 (CP3), #9 (CP4), plus instructor audit responses. A separate CP0 candidate PR was not confirmed in this review; check course submission history if needed. |
| Seed-specific checklist | **Needs direct comparison** | The professor points to `00_PROJECT_SEEDS`. This exact seed worksheet was not among the materials reviewed here. Compare its Seed 4 minimum viable version and auditor checklist before declaring full compliance. |

## Findings and corrections

### R1 — High priority: broken end-to-end pipeline sequencing
**Finding:** Before this review, `run_all.py` executed `prepare_data.py` at Step 2, though the final website builder requires `full_sample_summary.csv`, `full_sample_tests.csv`, regression outputs, and other files produced much later. The script subsequently read `outputs/explorer_data.json`, which the newer `prepare_data.py` no longer generates.

**Correction (merged into `main` via PR #11):** Step 2 now builds the historic prototype period summary directly from `checkpoint1_sample.csv`, and final website generation runs as Step 15. `prepare_data.py` uses the freshly created `full_sample_analysis.csv` when available and the committed compressed snapshot otherwise. This avoids silently rebuilding website plots from a stale compressed dataset after a fresh run.

**Verification required:** Install `requirements.txt` in a clean environment, run `python run_all.py` from the repo root with OpenAP available, and ensure each stage succeeds, including writing `outputs/website_data.json`. Then run `python verify_offline.py` and `python independent_hand_checks.py`. We have inspected the logic but have **not run this full procedure in this review**.

### R2 — High priority: outdated README / audit status
**Finding:** The previous README described Checkpoint 4 as unmerged, said the website still showed the five-anomaly prototype, and instructed fresh clones to use `checkpoint4-v1`.

**Correction (merged into `main` via PR #11):** Updated README to reflect the final `main` site and 209-anomaly analysis; appended an evidence-based resolution of instructor finding B1 to `audits/05_audit_response.md`. Past checkpoint reports remain historical records.

### R3 — Required final deliverable: presentation file
**Status:** Not yet in repository at the time of review. Commit the actual final slide deck before the course deadline. The instructor specifies a short class presentation with Q&A, a website demo, contributions from all members, and an emphasis on the main takeaway over development chronology. The prior instructor audit says to put URLs in **column G of the Team Projects sheet** and indicates a 9-minute or 10-minute limit depending on section; confirm your class section and current schedule.

### R4 — Project scope / transparent limitation
**Status:** Correctly disclosed. The third proposed research question, whether actual trading difficulty explains anomaly persistence, was not directly answered. The Tidy Finance return series could not be confidently matched to OpenAP portfolio returns. Do not describe hypothetical cost deductions as measured trading difficulty. The main causal question also remains associational; avoid saying publication *caused* the broad decline.

### R5 — Further independent review
The instructor explicitly warns about look-ahead bias, survivorship, p-hacking, data leakage, improper merges, and untraceable numbers. Janani's independent code/statistical audit should check those issues without assuming the earlier audits or our website interpretations are correct.

## Final manual verification commands

```bash
git clone https://github.com/iciargorospe/FIN331_FinalProject.git
cd FIN331_FinalProject
python -m pip install -r requirements.txt
python run_all.py
python verify_offline.py
python independent_hand_checks.py
python -m http.server 4173
```

Open `http://localhost:4173`. Confirm the final site displays 209 anomalies, filters and downloads work, and summary values agree with saved CSVs. Note that `run_all.py` requires access to the Open Asset Pricing host, while `verify_offline.py` uses the committed compressed analysis panel without downloading OpenAP inputs.

**Note:** These commands use the latest `main` branch, which now includes the requirements-audit fixes from PR #11. Full execution still needs verification in a clean environment with OpenAP access.

## Presentation recommendation

Begin with the main descriptive change (0.6911% to 0.3095% average monthly returns across 209 anomalies), then explain the three time windows and the key preferred regression result (additional post-publication estimate +0.0097 percentage points, p = 0.8837). Show the interactive website briefly; explain the robustness checks and important limitations. Focus on what classmates should learn and avoid presenting a chronological coding log.
