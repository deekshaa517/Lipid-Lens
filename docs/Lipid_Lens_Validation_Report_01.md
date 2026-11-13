# Lipid Lens Validation Report 01 — Two-factor ANOVA

**Application:** Lipid Lens (`index(7).html` baseline)  
**Test input:** `tests/lipidlens_import_ready.csv` (synthetic; 36 samples; 5 features)  
**Application export:** `LipidLens_Differential_lipidlens_import_ready_csv_significant.csv`  
**Reference:** `tests/reference_results.csv`, generated using SciPy and statsmodels with log2-transformed values and Type II ANOVA  
**Comparison:** `Lipid_Lens_ANOVA_Comparison.csv`

## Methods

The same balanced 3 radiation × 2 infection experiment was compared under an unnormalized log2-transformed factorial model. Lipid Lens export specifies half-minimum handling of missing values; the synthetic dataset has complete abundance measurements. Five significant ANOVA term rows were matched by feature and model term against independently generated statsmodels Type II ANOVA results. We checked F, raw p, and BH-adjusted q. Pass criterion: relative error < 1e-5 for each of the three statistics.

## Results

- 36 biological observations; five synthetic features in the reference input.
- Nine rows exported under the significant-only setting, representing three unique features.
- Five significant ANOVA terms matched the independently generated reference (five out of five).
- Maximum relative F difference: 1.20e-7.
- Maximum relative p and q difference: 1.36e-6.
- All 5 matched ANOVA rows passed the prespecified 1e-5 relative error tolerance for F/p/q.
- The five reference terms with q < 0.05 correspond exactly to the five significant ANOVA terms exported by Lipid Lens.

## Scope and limitations

- This benchmark supports numerical agreement **only for the balanced two-way ANOVA terms in this synthetic dataset**.
- The output is filtered to significant rows. Export the complete result table for row-by-row tests of nonsignificant features and effects.
- The four post-hoc contrast rows have not yet been independently validated against matched full-factorial model contrast calculations. They **must not** be benchmarked against Welch pairwise t-tests without matching assumptions and error estimates.
- The benchmark does not validate unbalanced design, missing data handling, preprocessing, paired tests, Welch ANOVA, PERMANOVA, PERMDISP, Brown–Forsythe, PCA, heatmaps, or browser-level reliability.
- Other mathematical unit checks previously identified an undefined F (`NaN`) handling issue requiring an explicit regression test and correction.

## Next validation steps

1. Export all results, including nonsignificant rows, for the same dataset.
2. Validate each planned pairwise contrast against a full factorial linear model with the same variance estimator and Holm-then-BH adjustment conventions.
3. Repeat two-way ANOVA checks with unbalanced cells, absent/constant features, and controlled missing data.
4. Re-run all checks after fixing any discovered statistical edge-case issues.

**Status:** Initial balanced factorial ANOVA validation passed; full module validation incomplete.
