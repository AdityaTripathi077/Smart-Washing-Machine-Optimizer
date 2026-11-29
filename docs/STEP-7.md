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
| 3 | Fix the 3 cases with no recommendation. Handle limited water. Keep the result clear (no resource savings shown). | Two rules added, so all 10,000 scenarios get a result. Water is capped at the supply. The report states that no overall saving is shown. | `src/fuzzy_controller.py`, `tests/test_fuzzy_coverage.py` |
| 4 | Fix the rule gaps, test water limits, justify cleaning targets, do not call the energy index electricity, re-run the comparison. | Comparison re-run on 10,000 scenarios. Cleaning targets are partly sourced from LG manuals and tested with a sensitivity check. The energy value is called a proxy everywhere. | `docs/STEP-4.md`, `results/step4_*` |
| 5 | At zero water the app still gave wash settings and only called the result unreliable. | At zero water supply the app now says Cannot wash and withholds every setting (no table, chart or CSV). Neither controller is run. | `src/product_predict.py`, `app/app.py`, `tests/test_app_ui.py`, `docs/STEP-5.md` |
| 6 | The zero-water test accepted a wash recommendation. Add a test for an explicit cannot-wash result. | Tests T15 (interface) and T16 (logic) added. T02 now uses 1% water. The CSV and recovery evidence was kept. The new tests fail when the fix is switched off. | `docs/STEP-6.md`, `tests/` |

## 3. Fresh-clone run check
This check is meant to be run on a fresh clone of the final branch, on a team member's computer.

```text
git clone https://github.com/AdityaTripathi077/Smart-Washing-Machine-Optimizer.git
cd Smart-Washing-Machine-Optimizer
git checkout step-7-final-documentation
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-runtime.txt
pip check > data/reports/step7_fresh_check.txt
python src/run_step6_checks.py >> data/reports/step7_fresh_check.txt
```

| Item | Result |
|---|---|
| Commit tested | `[enter the short commit id from git rev-parse --short HEAD]` |
| Python and OS | `[enter python --version and the operating system]` |
| `pip check` | `[enter: No broken requirements found]` |
| `run_step6_checks.py` | `[enter: PASS lines seen, for example 7 of 7]` |
| Evidence file | `data/reports/step7_fresh_check.txt` |

## 4. Presentation rehearsal
The presentation has 8 slides and must fit in 10 minutes. Record the real rehearsal here after practising with a timer.

| Item | Result |
|---|---|
| Rehearsal time | `[enter the time in minutes and seconds]` |
| Slide that overran or needed cutting | `[enter the slide and what was cut, or "none"]` |
| Demo sequence rehearsed | Normal wash, invalid input (dirt 15, load abc), limited water (10%) |
| Presenters per slide | `[enter who presents which slides]` |

## 5. Open issues, stated honestly
- No overall resource saving is shown. The lower water figure mainly comes from the water supply cap (see `docs/STEP-4.md`).
- The fuzzy rules are not tuned (list in `docs/STEP-4.md`).
- The genetic algorithm named in the project plan for M2 has not been implemented.
- With a very small water supply (1% to 19%) the app still shows a result with a warning. Only zero supply gives Cannot wash. The threshold is one constant in `src/product_predict.py`.
- The app was tested with Streamlit's headless tool. Only the CSV comparison was done in a real browser. Phones were not tested.
- The demonstration is local. There is no hosted link, so the UI evidence link is the GitHub page `docs/STEP-5.md`, which shows the screenshots and the run command.

## 6. Member contributions
| Member | Contribution |
|---|---|
| Aditya Tripathi | |
| Ajay Gangwar | |
| Nitin Kumar | |
| Priyanshu Rajput | |
