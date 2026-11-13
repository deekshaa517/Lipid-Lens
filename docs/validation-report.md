# Lipid Lens validation report — initial baseline

Status: **partial static/source-level testing only; application has not passed end-to-end validation.**

Frozen input: `index(7).html` uploaded November 12, 2026 (local time). GitHub pre-release should point to the equivalent committed `index.html`.

## Initial finding LL-001: undefined F-statistic treated as significant

The mathematical helper `pF(f, df1, df2)` returns `0` when `f` is not finite. This correctly accommodates `+Infinity` as a limiting extreme result, but **also returns zero for `NaN`**, which means an undefined test can be represented by an extremely significant p-value unless the calling function catches the invalid input. Fix by explicitly handling `NaN`/invalid degrees of freedom separately from positive infinity; propagate undefined values or mark tests invalid. Verify downstream handling of non-finite p-values, FDR, and the CSV export after the change.

## Scope of first package

- Simulated 3 × 2 factorial abundance data with six biological replicates per cell and five intentionally different feature behaviors.
- Independent Python references (SciPy and statsmodels); keep preprocessing consistent (log2 abundance, no normalization, no missingness) during comparisons.
- A Node source-extraction test harness for selected JavaScript mathematical helpers.

## Not yet validated

Full browser UI execution; import of the test file in Lipid Lens's actual MetaboAnalyst format; exact agreement on the differential workflow; Welch denominator df; PCA; heatmaps; PERMANOVA, PERMDISP, Brown–Forsythe; performance; browser support.

## Next required tasks

1. Transform the synthetic long/wide sample table to Lipid Lens's expected `M`/`T` format and confirm labels are correctly recognized.
2. Run the dataset through the actual application and export results.
3. Compare each exported F, p, df, and q against `tests/reference_results.csv` under matched settings.
4. Record pass/fail plus tolerance for each comparison, screenshot errors, and fix defects on a new development branch, not the frozen tag.
5. Expand to independently validated permutation and multivariate examples.

**Caution:** Numerical agreement is meaningful only when identical statistical models, transformations, and factor/contrast conventions are used. The reference file includes Type II two-way tests; inspect which effect convention Lipid Lens is actually computing before concluding a mismatch is a bug.
