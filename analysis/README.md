# Analysis folder — EMR adoption research

This folder contains a reproducible starting point for analyzing the anonymized survey dataset. It does not contain actual study findings because no real participant data has been supplied yet.

## Files
- `analysis_plan.md` — research-question mapping and analysis approach.
- `analyze_emr_data.py` — Python script for descriptive summaries and simple exploratory analysis.
- `results/` — generated outputs are written here when the script is run.
- `findings_template.md` — template for reporting real results.

## Requirements
Python 3.9 or later, pandas, and matplotlib.

Install packages:
```bash
python -m pip install pandas matplotlib
```

Run from the project root:
```bash
python analysis/analyze_emr_data.py
```

Or run while inside this folder:
```bash
python analyze_emr_data.py
```

The script expects `data/emr_survey_template.csv` (or a completed file at that path). It will warn if the file contains only headers. Do not report empty-template outputs as findings.

## Interpretation cautions
- Descriptive statistics summarize only the respondents who actually participated.
- A convenience or purposive sample from accessible sites does not represent every hospital in Ethiopia.
- Likert item averages should be interpreted cautiously; show response distributions where possible.
- Perceived benefits are not measured clinical outcomes.
- Cross-sectional self-report data cannot establish causation.
