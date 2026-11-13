# Lipid Lens - Documentation

This directory contains the scientific documentation, statistical methodology, validation reports, and reproducibility guidelines for **Lipid Lens**, a browser-based platform for lipidomics and metabolomics data analysis.

## 1. Project Overview

Lipid Lens was developed to provide researchers with an accessible environment for exploring complex lipidomics datasets through data visualization, statistical analysis, and guided experimental comparisons.

The platform aims to simplify analytical workflows while maintaining statistical transparency, reproducibility, and biological interpretability.

**Website:** https://lipidlens.org

## 2. Statistical Methodology

Documentation will describe the mathematical approaches, assumptions, and implementation details for the analytical methods supported by Lipid Lens.

These include:

- Principal Component Analysis (PCA)
- One-way and two-way ANOVA
- Welch's ANOVA and Welch's t-tests
- PERMANOVA and PERMDISP
- Brown–Forsythe test
- Multiple-testing correction
- Data normalization and preprocessing
- Differential abundance analysis and volcano plots
- Heatmap generation and hierarchical clustering

Each method will be documented with its intended application, assumptions, limitations, and interpretation.

## 3. Software Validation

Lipid Lens will undergo systematic validation against independently calculated statistical reference results.

Validation will focus on:

1. Numerical accuracy of statistical calculations.
2. Agreement with established statistical software.
3. Correct identification of significant features.
4. Appropriate handling of experimental factors and interactions.
5. Robustness to missing values, unequal sample sizes, and heterogeneous variance.
6. Reproducibility of analytical outputs.

Validation datasets and test scripts will be maintained in the `tests/` directory.

**Validation status:** In progress. The presence of an analytical method in Lipid Lens does not indicate that its implementation has completed independent validation.

## 4. Benchmarking

Benchmarking will evaluate the performance of Lipid Lens using simulated and experimental lipidomics datasets.

Planned comparisons include:

- Numerical agreement with R and Python statistical implementations.
- Comparison with MetaboAnalyst under matched analytical settings.
- Computational performance across different dataset sizes.
- Reproducibility of statistical results and exported files.

## 5. Reproducibility

The project aims to support reproducible scientific analysis through documented preprocessing settings, statistical methods, benchmark datasets, and version-controlled software development.

Future documentation will include software dependencies, reference implementations, and instructions for reproducing validation results.

## 6. Planned Documentation

The following documents will be added as development progresses:

| Document | Purpose |
|---|---|
| `statistical-methods.md` | Mathematical foundations and implementation details |
| `validation-report.md` | Numerical validation results and identified discrepancies |
| `benchmarking.md` | Comparisons with established analytical tools |
| `data-formats.md` | Supported input formats and sample metadata requirements |
| `reproducibility.md` | Instructions for reproducing analyses |

## 7. Project Information

**Lipid Lens**

Developed by Deeksha Surisetty  
Fornace Lab · Georgetown University

© 2026

**Project status:** Active development and statistical validation.
