# Step 7: Final documentation and presentation

## 1. What is final in this step
| Item | File |
|---|---|
| Final report (Markdown) | `report/final_report.md` |
| Final report (PDF) | `report/final_report.pdf` |
| Presentation (8 slides, with the Galgotias University logo) | `presentation/project_presentation.pptx` |
| Presentation (PDF copy) | `presentation/project_presentation.pdf` |
| README with a quick start for reviewers | `README.md` |
| Short runtime requirements (no Jupyter) | `requirements-runtime.txt` |
| UI evidence page for the local app (screenshots and run instructions) | `docs/STEP-5.md` |
| Test evidence | `docs/STEP-6.md` and `results/step6/` |

## 2. Feedback received and what was done
| Step | Feedback | What was done | Where |
|---|---|---|---|
| 1 | Correct the sketch link, make the invalid test repeatable, explain the inputs unused by the baseline. | `STEP-1.md` links `Sketch.jpeg` and explains the ignored inputs. `validate_data.py` takes a file path. Invalid fixtures are committed in `data/invalid/` and `data/invalid_input.csv`, with `tests/test_validation.py`. | `docs/STEP-1.md`, `tests/test_validation.py` |
| 2 | Make the generator command and seed easy to find. Keep invalid scenarios separate when regenerating. | Seed 42 and the command are in `README.md` and `data/README.md`. Invalid rows are kept apart, and a test checks that regeneration reproduces the data. | `README.md`, `tests/test_generation_reproducible.py` |
| 3 | Fix the 3 cases with no recommendation. Handle limited water. Keep the result clear (no resource savings shown). | Three rules added (rules 11 to 13 in `docs/STEP-3-FUZZY-RULES.md`), so all 10,000 scenarios get a result. Water is capped at the supply. The report states that no overall saving is shown. | `src/fuzzy_controller.py`, `tests/test_fuzzy_coverage.py` |
| 4 | Fix the rule gaps, test water limits, justify cleaning targets, do not call the energy index electricity, re-run the comparison. | Comparison re-run on 10,000 scenarios. Cleaning targets are partly sourced from LG manuals and tested with a sensitivity check. The energy value is called a proxy everywhere. | `docs/STEP-4.md`, `results/step4_*` |
| 5 | At zero water the app still gave wash settings and only called the result unreliable. | Done on 6 Dec 2026 (before this the claim in this table was not true). At 0% water `recommend()` now returns a Cannot wash result with no settings and runs neither controller. The app shows only the message: no table, chart or CSV. 1% to 19% water still gives a result with a warning. | `src/product_predict.py`, `app/app.py`, `tests/test_app_ui.py`, `docs/STEP-5.md` |
| 6 | The zero-water test accepted a wash recommendation. Add a test for an explicit cannot-wash result. | T16 (logic, 8 tests in `ZeroWaterTests`) and T15 (interface, 3 tests) added. The lower-boundary interface test now uses 1% water. In a throw-away copy with the fix switched off, 5 of the 8 logic tests fail (`results/step6/retest_zero_water_logic.txt`). The logic retest is saved; the interface retest must be run on a computer with Streamlit (`python src/run_step6_checks.py`). | `docs/STEP-6.md`, `tests/`, `results/step6/` |
| 5, 6, 7 | Review of 6 Dec 2026: the Step 7 claim did not match the code, the fresh-check and contribution tables were empty. | Code fixed and retested as above. Step 6 evidence (`results/step6/`, `src/run_step6_checks.py`, `src/compare_step6_predictions.py`, the two CSV files) was missing from this branch and has been added. The fresh-check table is now filled by `src/run_fresh_check.py` and the contribution table is taken from the Git history. | this file, `results/step6/` |

## 3. Fresh-clone run check
Run on a fresh clone of the final branch, on a team member's computer:

```text
git clone https://github.com/AdityaTripathi077/Smart-Washing-Machine-Optimizer.git
cd Smart-Washing-Machine-Optimizer
git checkout step-7-final-documentation
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-runtime.txt
python src/run_fresh_check.py
```

`src/run_fresh_check.py` runs `pip check` and `python src/run_step6_checks.py`, saves the output in `data/reports/step7_fresh_check.txt` and writes the table below itself, so the values are the real ones from that computer. Until it has been run on a team computer the table says so.

<!-- FRESH-CHECK-START -->
| Item | Result |
|---|---|
| Commit tested | Not run yet on a team computer |
| Python and OS | Not run yet on a team computer |
| `pip check` | Not run yet on a team computer |
| `run_step6_checks.py` | Not run yet on a team computer |
| Evidence file | `data/reports/step7_fresh_check.txt` (created by the script) |
<!-- FRESH-CHECK-END -->

## 4. Presentation rehearsal
The presentation has 8 slides and must fit in 10 minutes. Record the real rehearsal here after practising with a timer.

| Item | Result |
|---|---|
| Rehearsal time | Not recorded yet |
| Slide that overran or needed cutting | Not recorded yet |
| Demo sequence rehearsed | Normal wash, invalid input (dirt 15, load abc), limited water (10%) |
| Presenters per slide | Not recorded yet |

## 5. Open issues, stated honestly
- No overall resource saving is shown. The lower water figure mainly comes from the water supply cap (see `docs/STEP-4.md`).
- The fuzzy rules are not tuned (list in `docs/STEP-4.md`).
- The genetic algorithm named in the project plan for M2 has not been implemented.
- With a very small water supply (1% to 19%) the app still shows a result with a warning. Only zero supply gives Cannot wash (the test is `supply <= 0` in `recommend()` in `src/product_predict.py`).
- The zero-water interface tests (T15) were written on 6 Dec 2026 but need to be run on a computer with Streamlit installed. Until `python src/run_step6_checks.py` has been run again, `results/step6/ui_tests.txt` still shows the earlier 9 interface tests.
- The app was tested with Streamlit's headless tool. Only the CSV comparison was done in a real browser. Phones were not tested.
- The demonstration is local. There is no hosted link, so the UI evidence link is the GitHub page `docs/STEP-5.md`, which shows the screenshots and the run command.

## 6. Member contributions
| Member | Contribution (from the Git history) |
|---|---|
| Aditya Tripathi | GitHub `AdityaTripathi077` (about 69 commits). Committed the Streamlit app `app/app.py`; docs `STEP-1`, `STEP-4`, `STEP-5`, `STEP-6`, `Sketch.jpeg`; `notebooks/03_baseline_comparison.ipynb`; the three Step 5 screenshots in `docs/screenshots/`; the Step 6 evidence (`results/step6/*.txt`, `data/reports/step6_ui_prediction.csv`); and `presentation/project_presentation.pdf`. |
| Ajay Gangwar | GitHub `Ajay-5423` (39 commits). Committed the invalid-input files in `data/invalid/` and `data/invalid_input.csv`, `data/sample_input.csv`, `data/README.md`, `docs/STEP-3-FUZZY-RULES.md`, `docs/STEP-4.md` to `docs/STEP-6.md`, the Step 4 result files in `results/`, `README.md`, and the final report `report/final_report.md` and `report/final_report.pdf`. |
| Nitin Kumar | GitHub `Nitin Kumar` and `nitindebug2006` (15 commits). Committed `tests/test_product_predict.py`, `tests/test_app_ui.py`, `tests/test_fuzzy_matches_report.py`, `docs/STEP-3-BASELINE.md`, `docs/STEP-3-FUZZY-RULES.md`, `docs/STEP-4.md`, `docs/STEP-7.md`, `requirements.txt`, `requirements-runtime.txt`, `data/reports/step3_fuzzy_test_cases.md` and the Step 4 charts. |
| Priyanshu Rajput | GitHub `pr6419509-pixel` (24 commits). Committed `src/baseline.py`, `src/fuzzy_controller.py`, `src/product_predict.py`, `src/check_product_prediction.py`, `src/run_step6_checks.py`, `src/compare_step6_predictions.py`, the reference CSV `data/reports/step5_ui_reference_prediction.csv`, `data/reports/step3_baseline_vs_fuzzy.md`, `presentation/project_presentation.pptx` and the new `README.md`. |

The entries above come from the Git history of this repository (all branches, counted on 6 Dec 2026). Linking each GitHub account to a team member follows the file ownership already recorded in `docs/STEP-6.md`; each member should correct their own line if it is wrong.

AI assistance: the zero-water (Cannot wash) change, its tests and `src/run_fresh_check.py` (6 Dec 2026) were drafted with Claude (Anthropic).
