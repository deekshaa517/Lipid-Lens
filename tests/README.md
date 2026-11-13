# Lipid Lens Validation — starter tests

This is a **first-pass benchmark package**, not a validation certificate.

## Import into Lipid Lens

Upload `lipidlens_import_ready.csv` (36 synthetic samples; 6 groups × 6 samples, 5 features). This has `M` sample IDs and `T` group labels. No QC samples or missing values are included.

For comparison with `reference_results.csv`, choose **no normalization**, **no scaling**, all five features, and the differential-analysis flow that models **radiation (0Gy/2Gy/6Gy) × infection (Inf/NoInf)**. Lipid Lens's differential workflow applies log2 internally. Use a full two-factor design for the two-way ANOVA reference; any Welch test comparison must match the exact group definition in the `term` field.

`factorial_synthetic.csv` is the original table with explicit factor metadata for the independent Python analysis.

## Generate reference results

From repo root: `python tests/make_reference.py`

Requires NumPy, pandas, SciPy (with Welch support), and statsmodels. This regenerates `factorial_synthetic.csv` and `reference_results.csv` with a fixed random seed. Tests should be performed using **matching settings and statistical models**.

## Source-level tests

From repo root: `node tests/test_js_helpers.js index.html`

The script extracts selected helper functions **from index.html** and runs their original code. It currently reports one intentional failed test for undefined F-statistics (LL-001). A failure indicates the existing version requires investigation, not that a fixed version failed.

## Files

- `lipidlens_import_ready.csv`: wide dataset compatible with the app's `M`/`T` parser.
- `factorial_synthetic.csv`: factor-labeled source table.
- `reference_results.csv`: independent ANOVA and Welch references.
- `make_reference.py`: reproducible generator and reference calculator.
- `test_js_helpers.js`: initial source-level unit tests.

Do not include confidential experimental data in the public repository.
