# Data Analysis & Reproducibility Guide

## Analytical Approach
- **Method:** Quantitative descriptive statistical analysis (frequencies, percentages, means, and standard deviations) to rank key barriers hindering the transition from paper-based to electronic health records.
- **Software:** Python 3.10+ with `pandas` (or Microsoft Excel for tabular verification).

## Steps to Reproduce
1. Navigate to the `analysis/` directory:
   ```bash
   cd analysis
   ```
2. Install required library (if not already installed):
   ```bash
   pip install pandas
   ```
3. Run the analysis script:
   ```bash
   python analyze_survey.py
   ```
4. The script outputs ranked descriptive statistics to the console and generates `summary_results.csv`.
