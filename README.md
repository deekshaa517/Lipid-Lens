# Lipid Lens

**Explore the biology, not the clutter.**

Lipid Lens is a web-based platform for exploring lipidomics and metabolomics data through interactive visualization, statistical analysis, and streamlined data preparation. It is designed to help researchers move from high-dimensional feature tables to interpretable biological patterns without repeatedly restructuring their datasets.

**Website:** https://lipidlens.org

> **Development status:** Lipid Lens is an evolving research software project. Its statistical methods are being audited and benchmarked against established implementations. Outputs should be independently verified before use in publications, clinical decisions, or other consequential applications.

## Why Lipid Lens?

Lipidomics datasets often contain hundreds or thousands of measured features, multiple experimental groups, quality-control samples, and repeated or factorial experimental conditions. Exploring these datasets can require substantial data formatting and repeated adjustments to analysis parameters.

Lipid Lens aims to make these workflows more accessible through a browser-based interface that supports dataset exploration, visualization, and analysis. A central goal is to make analytical choices explicit, especially when researchers are comparing several biological factors or interpreting interactions between experimental conditions.

## Features and development goals

The application is being developed around the following capabilities. **Availability and validation status depend on the version of the application; this list is not a claim that every method has completed testing.**

- **Data import and preparation:** Work with wide-format CSV/Excel feature tables, experimental group labels, and quality-control samples.
- **Exploratory analysis:** Principal component analysis (PCA), heatmaps, and selectable sample groups.
- **Preprocessing:** Dataset filtering, normalization, and transformation options.
- **Differential analysis:** Group comparisons, effect estimates, statistical significance, multiple-testing correction, and volcano plots.
- **Factorial experimental designs:** Tools being developed for designs with multiple experimental factors, including interaction analyses.
- **Multivariate statistics:** PERMANOVA and PERMDISP are among the methods targeted for implementation and independent validation.
- **Export:** Downloadable visualizations and analysis results for downstream interpretation.

## Getting started

### Online

Visit **https://lipidlens.org** and follow the application's upload and analysis workflow.

### Using the source code

The project originated as a browser-based HTML/JavaScript application. See the files in this repository for the current source layout and entry point. Hosting and local-running instructions will be expanded as the codebase is organized for a versioned open-source release.

### Expected input

Lipid Lens is designed primarily around wide-format feature-abundance tables similar to MetaboAnalyst-ready datasets, with feature identifiers and sample/group metadata. Consult the current application's import instructions or example files for version-specific column requirements.

## Example workflow

1. Import a supported feature-abundance dataset.
2. Review sample identifiers, experimental groups, and quality-control labels.
3. Choose the samples and features to include.
4. Select preprocessing and normalization settings.
5. Explore PCA and heatmap patterns.
6. Configure an appropriate statistical comparison for the study design.
7. Review effect sizes, adjusted p-values, assumptions, and visualizations.
8. Export results and record the analysis settings.

**Important:** An overall ANOVA result or interaction effect does not, by itself, identify which individual groups differ. Appropriate follow-up contrasts and multiplicity correction are required.

## Validation and benchmarking roadmap

A major development priority is demonstrating that numerical outputs are correct, reproducible, and consistent with clearly specified statistical methods.

| Area | Planned checks |
| --- | --- |
| Data ingestion | Sample/feature orientation, missing cells, duplicates, QC handling, malformed files |
| Preprocessing | Filtering, normalization, transformations, missing-value handling |
| PCA | Component scores, explained variance, scaling, sample selection |
| Heatmaps | Input matrix, clustering distance/linkage, scaling and labels |
| Differential tests | Test statistics, degrees of freedom, p-values, contrasts and effect directions |
| Factorial ANOVA | Main effects, interactions, design balance, sums-of-squares conventions |
| Welch/Brown–Forsythe | Variance assumptions and agreement with established implementations |
| PERMANOVA/PERMDISP | Distance metrics, permutations, test statistics, dispersion diagnostics |
| Multiple testing | Benjamini–Hochberg adjusted p-values and thresholding |
| Outputs | CSV and figure export, parameter tracking, reproducibility |

### Benchmark strategy

- Create **synthetic datasets** with known null effects, main effects, interactions, unequal variances, and missing data.
- Compare results against **independent R or Python reference implementations** with matching parameters.
- Use **publicly reusable datasets** for realistic, reproducible demonstrations.
- Evaluate **runtime, robustness, and usability** across datasets and browsers.
- Publish benchmark scripts, input data, reference outputs, tolerances, and version information when available.

A benchmark result will be considered validated only after its reference method, settings, tolerance, and outcome are documented. No validation results are asserted in this README.

## Reproducibility and interpretation

Lipid Lens is intended to complement—not replace—careful experimental design and statistical interpretation. Researchers should evaluate biological replication, missing experimental combinations, test assumptions, multiple comparisons, and potential confounding before interpreting findings.

When reporting analyses, record the application version, sample selection, input data, normalization and filtering settings, statistical test, contrast definition, and multiple-testing correction.

## Project roadmap

- [ ] Audit and document the current code and implemented features
- [ ] Add independently verified benchmark datasets and automated regression tests
- [ ] Document statistical assumptions and unsupported study designs
- [ ] Improve the reproducibility of exported analysis settings
- [ ] Expand example datasets and user documentation
- [ ] Prepare a versioned, archived software release and methods manuscript

These are planned milestones, not completed validation claims.

## Contributing

Suggestions, reproducible bug reports, and benchmark comparisons are welcome. When reporting an issue, please include the application version, a minimal reproducible dataset (without confidential or unpublished information), expected behavior, observed behavior, and analysis settings.

## Citation

A software citation and archived release identifier will be added when a citable version is available. Until then, reference the repository and the specific release or commit used in your analysis.

## License

**License pending.** An open-source license will be added once the project's distribution and reuse terms have been selected. Until then, public visibility of the repository does not automatically grant permission to reuse or redistribute the code.

## Project information

Developed by **Deeksha Surisetty**  
Fornace Lab · Georgetown University  
© 2026

**Disclaimer:** Lipid Lens is a research software tool. Its analyses are not clinical diagnostic tests and should not be treated as independently validated unless supported by released benchmarking evidence.
d…]()
