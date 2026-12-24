# IoT and Mobile Applications for Smart Healthcare

**English** · [Français](README.fr.md) · [Nederlands](README.nl.md) · [Tiếng Việt](README.vi.md)

## A teaching laboratory for the MIAS Master’s at Centrale Lille

**[Master Management de l’intelligence artificielle en santé (MIAS) — Centrale Lille](https://centralelille.fr/formation/masters/master-mias/)**  
Management of Artificial Intelligence in Healthcare

Course designed and taught by **[Kim Phuc Tran](https://sites.google.com/view/kim-phuc-tran)**, **ENSAIT – Université de Lille · GEMTEX**. The laboratory connects his work on industrial AI, human-centred learning, explainability, federated learning and decision support with questions that healthcare students can investigate.

[Open the English laboratory](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=en) · [Official Master’s programme](https://centralelille.fr/formation/masters/master-mias/) · [Instructor’s website](https://sites.google.com/view/kim-phuc-tran)

Five workshops connect the signal, the model, the decision and the implementation project. Each provides adjustable parameters, computed results, meaningful SVG charts, a method guide, an interpretation question, reset controls and CSV/JSON exports.

**All data are synthetic or hypothetical.** They support method exploration, scenario comparison and explicit discussion of assumptions.

## Choose a language

The laboratory opens in English unless the link specifies another language. The **Language** menu offers English, French, Dutch and Vietnamese. Switching preserves the five cases’ parameters, written answers, selected case and open help sections. Labels, charts, methods, accessibility text and exported explanations follow the selected language. Catalogues and notebooks are available in English and French.

[English](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=en) · [Français](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=fr) · [Nederlands](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=nl) · [Tiếng Việt](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=vi)

To share a workshop in English, use `?lang=en#case-N`. The current language is stored only in the URL. Parameters and answers stay in tab memory. Original book titles and public source URLs are preserved.

## Five cases

| Case | Interactive workshop | Core activity | Standalone English notebook |
|---|---|---|---|
| 1 | [From a sensor to a usable measurement](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=en#case-1) | 20 min | [Colab](https://colab.research.google.com/github/kimphuctran/iot-applications-mobiles-sante-centrale-lille/blob/master/notebooks/en/01_acquisition_iomt.ipynb) · [File](notebooks/en/01_acquisition_iomt.ipynb) |
| 2 | [Performance depends on the population](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=en#case-2) | 25 min | [Colab](https://colab.research.google.com/github/kimphuctran/iot-applications-mobiles-sante-centrale-lille/blob/master/notebooks/en/02_validation_ia.ipynb) · [File](notebooks/en/02_validation_ia.ipynb) |
| 3 | [HCLM: an action must remain admissible](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=en#case-3) | 20 min | [Colab](https://colab.research.google.com/github/kimphuctran/iot-applications-mobiles-sante-centrale-lille/blob/master/notebooks/en/03_hclm_decision.ipynb) · [File](notebooks/en/03_hclm_decision.ipynb) |
| 4 | [Share a model, preserve the meaning of data](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=en#case-4) | 25 min | [Colab](https://colab.research.google.com/github/kimphuctran/iot-applications-mobiles-sante-centrale-lille/blob/master/notebooks/en/04_federation_fhir.ipynb) · [File](notebooks/en/04_federation_fhir.ipynb) |
| 5 | [A pilot requires resources and evidence](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=en#case-5) | 20 min | [Colab](https://colab.research.google.com/github/kimphuctran/iot-applications-mobiles-sante-centrale-lille/blob/master/notebooks/en/05_economie_evaluation.ipynb) · [File](notebooks/en/05_economie_evaluation.ipynb) |

Notebooks include questions, concise collapsible solutions and an optional extension. They import no files from GitHub and run independently of one another. French originals remain in `notebooks/`; English versions are in `notebooks/en/`.

## For students

1. Open a workshop and examine its initial result.
2. Change an assumption, read the method and explain what changes.
3. Open its notebook in Colab, choose **Runtime → Run all**, then change the parameter cell and run the subsequent cells again.

The interface needs no account or API key. Colab may require a Google account to execute a notebook; the same file also works in Jupyter. Dependencies are NumPy, pandas, matplotlib and scikit-learn.

Notebook 2 trains a small random forest on fictional people. It compares a window-level split with a person-level split and reports confusion and calibration for the synthetic test population. The browser case separately illustrates expected counts and prevalence arithmetic; it does not train a model in the browser.

Each English notebook exports its constructed data and results to `outputs_case_N` (the French originals use `sorties_cas_N`). In Colab, use the **Files** panel to download them. Student parameters can be changed without importing the repository. Reference checks are separate from student scenarios, or test a structural property rather than a fixed student answer.

## Reference values and limits

| Case | Default scenario |
|---|---|
| 1 | 500 Hz for 30 min at 16 bits: 1.8 MB raw; 18,000 application packets of 50 samples; 95% expected coverage. The energy model includes the radio only. |
| 2 | 90% sensitivity, 95% specificity and 1% prevalence: PPV ≈ 15.38%. If no positive result is expected, PPV remains undefined. |
| 3 | 200 requests/day; two people × 4 h/day; 3 min/review: capacity 160/day and workload ratio 1.25. The teaching limit of 0.9 closes the deferral gate. |
| 4 | Counts 100/300/600 and updates +0.02/+0.04/−0.01: aggregate 0.008; without C, 0.035; without a participating population, no average. |
| 5 | 10 h/day required versus 8 h/day available; annual shortfall 500 h; first-year resources €161,500. At three events/person/day: €217,750 and a shortfall of 1,750 h. |

The FHIR check covers four local contract conditions: 5,000 values, 2 ms, mV and no contradiction between `value[x]` and `dataAbsentReason`. Complete FHIR R4 validation, profiles, terminology and resolution of Patient/Device references are complementary checks. An export deliberately retains inconsistencies selected for the exercise.

HCLM thresholds for quality, freshness, workload and audit are declared exercise assumptions. Error and delay bounds are model inputs; estimating them requires a separate audit protocol. Professional authority is an explicit scenario condition. Conditions are conjunctive: a high score cannot compensate for expired evidence or an infeasible alternative. HCLM provides the framework for connecting evidence, authority and capacity.

## Run the site locally

From the repository root:

```bash
python -m http.server 8000
```

Open `http://localhost:8000/?lang=en`. An HTTP server allows JSON loading; opening `index.html` directly with `file://` may block it.

The site uses static HTML, CSS and native JavaScript. No build process, application server, CDN, tracker, remote font or AI service is needed. Automatic requests load files from the same site only. External Colab, GitHub and source links open when selected.

## Files and maintenance

- `data/module_index.json`: canonical metadata, five stable anchors, both notebook paths, repository and **master** branch, official programme and instructor links.
- `assets/models.js`: pure numerical models shared by all four languages.
- `assets/content.js`: canonical French teaching copy.
- `assets/i18n.js`: translations and page content in four languages.
- `assets/lab.js` and `assets/lab.css`: controls, charts, language switching and accessible interface.
- `notebooks/` and `notebooks/en/`: standalone French and English notebooks.
- `data/books_catalogue.json`: 26 public bibliographic entries, with editorial status, English descriptions and original titles.
- `law/legal.json`: 30 dated legal references and guidance entries, with English translations; review them before deployment.
- `tools/build_notebooks.py`: authoring source for French notebooks.
- `tools/execute_notebooks.py` and `tools/execute_notebooks_en.py`: local execution of ordinary Python cells, capturing text, tables and figures without a network kernel.
- `tools/translate_notebooks_en.py`: English notebook authoring and translation source; the calculations remain identical.
- `tests/`: numerical boundary tests and language/metadata checks.

No book manuscript or private document is distributed. Published, in-press, forthcoming and manuscript/proposal statuses remain distinct. Third-party material retains its own rights and licences.

## Verification

```bash
npm test
python -m pip install -r requirements.txt
python tools/execute_notebooks.py
python tools/execute_notebooks_en.py
```

Numerical tests cover zero capacity, no participating centre, undefined PPV, total packet loss, radio saturation, renormalisation, observation inconsistencies and cost arithmetic. Local execution reports are stored in `.validation/`, which is not published.

The language checks cover placeholders, translated metadata and preservation of parameters and written answers across a language change. A browser review also needs to check visual layout, focus, keyboard navigation and downloads in all four languages.

## Data, access and accessibility

Simulations do not send parameters or notes anywhere. State stays in tab memory without persistent storage. The JSON report includes the free-text answer only when the student chooses to export it. CSV exports contain results calculated from the scenario’s synthetic data.

Case navigation supports arrow keys, Home and End. Inputs have labels; SVG charts have titles and descriptions; essential results are also available as text or tables. Statuses use words in addition to colour. Layout adapts to small screens and respects reduced-motion preferences. The selected language updates the document language and accessibility text.

## Sources, citation and licences

Primary sources are linked in the notebooks and interface: HL7 FHIR R4, McMahan et al. (2017), scikit-learn, Guo et al. (2017), IMDRF, DECIDE-AI and the instructor’s research. Cite `CITATION.cff` for the laboratory and the original publications when using their methods.

- Python and JavaScript code: **MIT**, see [LICENSE](LICENSE).
- Original teaching text and figures: **CC BY 4.0**, see [LICENSE-CONTENT.md](LICENSE-CONTENT.md).
- Cited third-party sources: the respective authors’ and publishers’ rights and licences.
