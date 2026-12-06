# Step 6: Testing and validation

## Project and environment
- Project: SC02 Smart Washing Machine Decision and Resource Optimizer (Product V1, `app/app.py`).
- Branch: `step-6-testing`.
- Commit tested: `ae85fe1` (the earlier run of 26 Nov; the zero-water retest of 6 Dec 2026 is described under T15 and T16)
- Python and dependencies: Python 3.14.3, streamlit 1.67.0, pandas 3.1.1, numpy 2.5.5 (from `results/step6/environment.txt`).
- Launch from the repository root: `python -m streamlit run app/app.py`
- Reference input: the "Normal wash" example (dirt 5, load 4.0 kg, cotton, water 100%).

## How the tests were run
- **UI checks** use Streamlit's headless AppTest. It runs the real `app/app.py`, types into the form, clicks the buttons and reads what the screen shows. No browser window is used.
- **Unit checks** use `python -m unittest`.
- **Browser check (T09b):** a team member ran the app in a real browser, downloaded the CSV and compared it with the reference using `src/compare_step6_predictions.py`.
- All automated checks were run on a team member's own computer with `python src/run_step6_checks.py`, and the output is saved in `results/step6/`.

## Planned tests and results
Each result was observed when the command in the Evidence section was run.

| ID | Input or action | Expected behaviour | Actual result | Status |
|---|---|---|---|---|
| T01 | Normal wash example, click Recommend settings | A table with wash time, water, detergent and spin for both methods, with units. No error. A CSV download button. | Table rows Wash time, Water, Detergent, Spin speed. Baseline 45 / 60 / 50 / 1000, fuzzy 52.5 / 60.0 / 55.0 / 1235. No error. Download button present. | PASS (automated UI test) |
| T02 | Lower boundary: dirt 0, load 0.5, delicate, water **1** (changed from 0 on 6 Dec 2026, because 0% water is now Cannot wash, see T15) | Inputs accepted, result shown with a low-water warning. | Logic check (6 Dec): fuzzy 27.33 min, 1.0 L water (capped), 24.83 ml, 565 rpm, supply warning on. The interface run with water 1 is part of the rerun in T15. | PASS (logic); interface rerun needed |
| T03 | Upper boundary: dirt 10, load 8, heavy, water 100 | Inputs accepted, result shown. | Accepted. Fuzzy 77.67 min, 86.83 L, 85.17 ml, 1235 rpm. | PASS |
| T04 | Dirt score 15 | Show the allowed range and no result. | Message `dirt_score: use a value from 0 to 10.` No table. | PASS |
| T05 | Dirt score `abc` | Ask for a number and no result. | Message `dirt_score: enter a number.` No table. | PASS |
| T06 | Clear the Load field | Ask for a value and no result. | Message `load_kg: enter a value.` No table. | PASS |
| T07 | Disposable copy with `src/fuzzy_controller.py` renamed | Explain that the controller file is missing, hide the form. | Message contains `src/fuzzy_controller.py is missing`. Form hidden (0 input fields). No crash. | PASS |
| T08 | Restore the file in the copy and relaunch | The form returns and the normal case works. | No error and the 3 input fields are back. | PASS |
| T09a | Compare the screen table with direct calls to the baseline and fuzzy code for all four examples | Every value agrees. | All values equal (`test_screen_result_equals_direct_controller_calls`, `test_normal_case_shows_both_methods_and_matches_the_code`). | PASS |
| T09b | Download the CSV from the browser and run `python src/compare_step6_predictions.py` | PASS: inputs and outputs match the reference CSV. | Downloaded `washing_recommendation.csv` from the running app (Normal wash), saved it as `data/reports/step6_ui_prediction.csv` and ran the script. It printed "PASS: all inputs, baseline outputs and fuzzy outputs match." Fuzzy water 60.0 L, wash time 52.5 min. | PASS |
| T10 | `python -m unittest -v tests.test_product_predict` | All validation and result checks run and finish with OK. | Earlier run on a team computer: 15 tests, OK (`results/step6/t10_unit_tests.txt`). After the zero-water tests were added: 23 tests, OK (`results/step6/retest_zero_water_logic.txt`, cloud sandbox). The team computer log is overwritten when `run_step6_checks.py` is run again. | PASS |
| T11 | `python -m unittest -v tests.test_app_ui` | All interface checks run and finish with OK. | Earlier run: 9 tests, OK. The file now has 12 tests (3 new, T15). | 9 PASS; 12-test rerun needed |
| T12 | Limited water example (10% water) | Warnings about the supply, fuzzy water capped. | Warnings: below the 20 L needed, fuzzy reduced to the supply, baseline recommends 60 L. Fuzzy water 10.0 L. | PASS |
| T13 | Enter bad data, then fix it and run again | The app recovers. | No error and a table after the fix. | PASS |
| T15 | Zero water in the interface: dirt 5, load 4, each of the 4 fabrics, water 0, click Recommend settings | Only the message `Cannot wash: ...`. No settings table, no chart, no CSV download button, no exception. Then 1% water still gives a result, and a valid run after Cannot wash works again. | 3 tests written in `tests/test_app_ui.py` (`test_zero_water_says_cannot_wash_and_shows_no_settings`, `test_one_percent_water_still_shows_a_result`, `test_after_cannot_wash_a_valid_run_works_again`). Their screen code was executed with a stand-in for Streamlit and gave table 0, chart 0, download 0 at 0% water (`results/step6/retest_zero_water_logic.txt`). They have not yet been run with the real Streamlit tool. | **NOT RUN** (needs Streamlit; run `python src/run_step6_checks.py`) |
| T16 | Zero water in the logic: `pp.recommend` with water 0, 0.0, 0.00, -0, all fabrics, extreme dirt and load | `can_wash` is False, message starts with `Cannot wash`, no `baseline` or `fuzzy` keys, neither controller is called, the table is empty and the CSV export raises an error. 1% water still gives a result. | 8 tests in `ZeroWaterTests`, all OK. With the fix switched off in a throw-away copy, 5 of the 8 fail. Whole file: 23 tests, OK. | PASS |
| T14 | Earlier tests: `tests/test_fuzzy_coverage.py`, `test_fuzzy_matches_report.py`, `test_validation.py`, `test_generation_reproducible.py`, and `src/compare_controllers.py` | Still pass after the app was added. | All finished with their pass message. Comparison: 10,000 compared, 0 with no output. | PASS |

## Evidence
| Test ID | File path or exact observed output |
|---|---|
| T01-T03, T09a, T12 | `results/step6/ui_tests.txt` (Ran 9 tests, OK) |
| T04-T06, T13 | `results/step6/ui_tests.txt` |
| T07, T08 | `results/step6/ui_tests.txt` (`test_missing_controller_is_explained_then_recovers`) |
| T10 | `results/step6/t10_unit_tests.txt` (Ran 15 tests, OK) and `results/step6/retest_zero_water_logic.txt` (23 tests, OK) |
| T15, T16 | `results/step6/retest_zero_water_logic.txt` (T16 and the screen smoke check). T15 real run: `results/step6/ui_tests.txt` after `python src/run_step6_checks.py` |
| T11 | `results/step6/ui_tests.txt` |
| T14 | `results/step6/regression_fuzzy_coverage.txt`, `regression_fuzzy_report.txt`, `regression_validation.txt`, `regression_generation.txt`, `regression_compare.txt` |
| T09b | `data/reports/step5_ui_reference_prediction.csv` (reference) and `data/reports/step6_ui_prediction.csv` (CSV downloaded from the running app) |
| Environment | `results/step6/environment.txt` |

## Failures, fixes and retests
| Test ID | What failed | What changed and where | Result of repeating the case and a normal case |
|---|---|---|---|
| T01 (development) | The first version of the app printed a Streamlit session-state warning because the fabric list was given both a default index and a stored value. | Removed the `index` argument in `app/app.py`. The default now comes from the stored value only. | The warning no longer appears and the normal case still passes. |

| T12 and the zero-water limit (review of 6 Dec 2026) | At 0% water the app still showed wash settings, a chart and a CSV download; no test required a Cannot wash result. The Step 7 report said it was fixed, which was not true. | `recommend()` in `src/product_predict.py` returns a Cannot wash result at 0% water without running either controller; `app/app.py` shows only the message; `notes_for`, `result_table`, `result_to_dict` and `result_to_csv` withhold settings. Tests T15 and T16 added; T02 now uses 1% water. | T16: 23 of 23 logic tests OK; the new tests fail when the fix is switched off. T15 still needs a real Streamlit run. |

No other failures were found. These checks cover the app and its saved controllers only.

## Known limits
- Only T09b (the CSV download and comparison) was done in a real browser. The other checks used the headless Streamlit test tool, not real browsers or devices. Screen layout on phones was not tested.
- At 0% water the app says Cannot wash and shows no settings or export (T15, T16). From 1% to 19% water it shows a result with a warning.
- A match between the screen and the code shows consistency on the tested inputs. It does not show that the recommendations are right for real washing machines. All data and assumptions are simulated.
- The fuzzy rules still ask for more water than the supply in many scenarios (see `docs/STEP-4.md`). The app caps the water and warns, but the rules are not yet tuned.

## Contributions
| Member | Contribution (from the Git history) |
|---|---|
| Aditya Tripathi | GitHub `AdityaTripathi077` (about 69 commits). Committed the Streamlit app `app/app.py`; docs `STEP-1`, `STEP-4`, `STEP-5`, `STEP-6`, `Sketch.jpeg`; `notebooks/03_baseline_comparison.ipynb`; the three Step 5 screenshots in `docs/screenshots/`; the Step 6 evidence (`results/step6/*.txt`, `data/reports/step6_ui_prediction.csv`); and `presentation/project_presentation.pdf`. |
| Ajay Gangwar | GitHub `Ajay-5423` (39 commits). Committed the invalid-input files in `data/invalid/` and `data/invalid_input.csv`, `data/sample_input.csv`, `data/README.md`, `docs/STEP-3-FUZZY-RULES.md`, `docs/STEP-4.md` to `docs/STEP-6.md`, the Step 4 result files in `results/`, `README.md`, and the final report `report/final_report.md` and `report/final_report.pdf`. |
| Nitin Kumar | GitHub `Nitin Kumar` and `nitindebug2006` (15 commits). Committed `tests/test_product_predict.py`, `tests/test_app_ui.py`, `tests/test_fuzzy_matches_report.py`, `docs/STEP-3-BASELINE.md`, `docs/STEP-3-FUZZY-RULES.md`, `docs/STEP-4.md`, `docs/STEP-7.md`, `requirements.txt`, `requirements-runtime.txt`, `data/reports/step3_fuzzy_test_cases.md` and the Step 4 charts. |
| Priyanshu Rajput | GitHub `pr6419509-pixel` (24 commits). Committed `src/baseline.py`, `src/fuzzy_controller.py`, `src/product_predict.py`, `src/check_product_prediction.py`, `src/run_step6_checks.py`, `src/compare_step6_predictions.py`, the reference CSV `data/reports/step5_ui_reference_prediction.csv`, `data/reports/step3_baseline_vs_fuzzy.md`, `presentation/project_presentation.pptx` and the new `README.md`. |

The entries above come from the Git history of this repository (all branches, counted on 6 Dec 2026). Linking each GitHub account to a team member follows the file ownership already recorded in `docs/STEP-6.md`; each member should correct their own line if it is wrong.

AI assistance: the zero-water (Cannot wash) change, its tests and `src/run_fresh_check.py` (6 Dec 2026) were drafted with Claude (Anthropic).
