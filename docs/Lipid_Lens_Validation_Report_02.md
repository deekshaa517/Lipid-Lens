# Lipid Lens Validation Report 02 — Full balanced factorial ANOVA and planned contrasts

**Application baseline:** `index(7).html`, frozen `v0.1.0-alpha` candidate (version assignment should be verified in GitHub).

**Application output:** `LipidLens_Differential_lipidlens_import_ready_csv_all_results.csv`

**Dataset:** `tests/factorial_synthetic.csv` (36 samples, 5 synthetic features, balanced 3 × 2 factorial design).

**Reference:** `tests/reference_results.csv` plus independent full-model contrasts computed in Python using statsmodels OLS, patsy and SciPy.

## Analysis settings

The application export specifies two-way ANOVA, radiation and infection factors, `none` normalization, `halfmin` missing-value setting, and log2 transformation. All 36 synthetic input observations are complete, so imputation has no effect. ANOVA references use Type II sums of squares on log2 values. Planned contrasts compare infection levels **within each radiation level**, using the pooled residual variance and degrees of freedom from the full factorial model. Post-hoc raw p-values are adjusted using Holm within each lipid's three contrasts, followed by Benjamini–Hochberg across the five features separately for each contrast. The pairwise contrast reference is **not** an unequal-variance Welch t-test.

## Results

- Full application export: **30 rows**, consisting of 15 ANOVA effects and 15 planned contrasts across five features.
- Checked **105 numerical outputs** against independent references: 15 F-statistics, 15 ANOVA p-values, 15 ANOVA BH q-values, and 15 each of contrast effects, contrast p-values, Holm-adjusted p-values, and contrast BH q-values.
- **105/105 numerical comparisons passed**, using a pass criterion of **absolute difference ≤ 1 × 10⁻¹⁰ OR relative difference < 1 × 10⁻⁵**.
- Largest relative error over all metrics was approximately **6.13 × 10⁻⁶**, for a small signed effect estimate. Largest absolute F-statistic difference was approximately **1.67 × 10⁻⁵**.
- Significant rows at q ≤ 0.05: 2 radiation main effects, 2 infection main effects, 1 interaction effect, and 4 planned contrasts = **9 rows**, consistent with the previous significant-only export.
- `null` and `heteroscedastic` synthetic features had no significant ANOVA effects or planned contrasts at q ≤ 0.05.

## Caveats

This validates numerical results for **one complete, balanced factorial synthetic dataset**, not general operating characteristics. A handful of null-feature tests does not establish false discovery rate control or Type I error calibration. The heteroscedastic feature does not establish validity under unequal variances, as the default factorial OLS model pools residual variances. The full-results export does not include degrees of freedom, so these were inferred from the fixed design/reference implementation; verify degrees of freedom in a future export/test. Verify identical data processing and sample inclusion in a browser-level test. The HTML's non-finite F (`NaN`) handling issue remains outstanding.

**Parsing note:** The feature literally named `null` must be read as a string (e.g., `pd.read_csv(..., keep_default_na=False)`); otherwise pandas may incorrectly convert it to a missing value.

## Artifacts

- `tests/full_anova_comparison.csv`: all 105 observed/reference comparisons and error metrics.
- `tests/validate_full_anova.py`: script to reproduce the independent comparisons; expects the earlier starter package's test datasets and the application export under `/mnt/data` as currently written (adjust paths for repository use).

## Next steps

1. Fix non-finite F/p-value handling and add regression tests.
2. Test deliberately **unbalanced** factorial designs, constant features, missing values, and unequal variances.
3. Benchmark Welch one-way ANOVA and Welch pairwise contrasts separately.
4. Benchmark PERMANOVA/PERMDISP and preprocessing pipeline.
