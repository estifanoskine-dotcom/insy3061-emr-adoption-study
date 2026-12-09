"""
Descriptive analysis for the EMR adoption research project.
Input: ../data/emr_survey_template.csv relative to this script.
Outputs: analysis/results/*.csv and *.png

This script does not create or invent participant responses.
Run only after entering genuine, anonymized survey data.
"""
from pathlib import Path
import sys
import pandas as pd
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
PROJECT_ROOT = HERE.parent
DATA_FILE = PROJECT_ROOT / "data" / "emr_survey_template.csv"
OUT = HERE / "results"
OUT.mkdir(exist_ok=True)

LIKERT_COLS = [
    "tech_equipment_likert", "tech_power_likert", "tech_connectivity_likert",
    "tech_usability_likert", "tech_support_likert",
    "org_management_likert", "org_training_likert", "org_workflow_likert",
    "org_policy_likert",
    "human_confidence_likert", "human_acceptance_likert",
    "human_workload_concern_likert",
    "financial_resources_likert", "security_trust_likert",
    "outcome_retrieval_likert", "outcome_delay_likert",
    "outcome_continuity_likert", "outcome_legibility_likert",
    "outcome_duplication_likert",
]
CATEGORICAL_COLS = [
    "facility_type", "respondent_role", "years_experience",
    "emr_status", "record_method", "region"
]
LIKERT_LABELS = {
    1: "Strongly disagree", 2: "Disagree",
    3: "Neither agree nor disagree", 4: "Agree",
    5: "Strongly agree", 8: "Not applicable"
}

def main():
    if not DATA_FILE.exists():
        print(f"ERROR: Dataset not found: {DATA_FILE}")
        sys.exit(1)

    df = pd.read_csv(DATA_FILE, dtype=str, keep_default_na=False)
    if len(df) == 0:
        print("No response rows found. The CSV currently contains only headers.")
        print("Enter genuine anonymized responses before running analysis.")
        return

    if "response_id" not in df.columns:
        print("ERROR: Missing required response_id column.")
        sys.exit(1)

    # Remove fully blank rows; do not silently remove duplicate participant records.
    df = df.loc[~(df.fillna("").apply(lambda row: all(str(v).strip() == "" for v in row), axis=1))].copy()
    if df.empty:
        print("No non-empty response rows found. No results generated.")
        return

    duplicate_ids = df["response_id"].astype(str).duplicated(keep=False)
    if duplicate_ids.any():
        dupes = df.loc[duplicate_ids, "response_id"].tolist()
        print("WARNING: Duplicate response IDs detected:", dupes)
        print("Resolve duplicates using the data collection records before interpreting results.")

    n = len(df)
    (OUT / "sample_size.txt").write_text(
        f"Non-empty records loaded: {n}\n"
        "This count is not necessarily the number of eligible completed questionnaires; "
        "check inclusion and exclusion rules manually.\n",
        encoding="utf-8"
    )

    # Categorical distributions
    for col in CATEGORICAL_COLS:
        if col in df.columns:
            s = df[col].astype(str).str.strip()
            s = s[s != ""]
            if not s.empty:
                counts = s.value_counts(dropna=False).rename_axis("category").reset_index(name="count")
                counts["percent_of_nonmissing"] = (counts["count"] / counts["count"].sum() * 100).round(1)
                counts.to_csv(OUT / f"{col}_distribution.csv", index=False)

    # Likert distributions. Code 8 is kept separate as Not applicable.
    for col in LIKERT_COLS:
        if col not in df.columns:
            continue
        raw = df[col].astype(str).str.strip()
        numeric = pd.to_numeric(raw.replace("", pd.NA), errors="coerce")
        invalid = numeric.notna() & ~numeric.isin([1, 2, 3, 4, 5, 8])
        if invalid.any():
            print(f"WARNING: {col} contains invalid values: {sorted(numeric[invalid].unique().tolist())}")
        valid = numeric[numeric.isin([1, 2, 3, 4, 5, 8])]
        if valid.empty:
            continue
        counts = valid.value_counts().reindex([1,2,3,4,5,8], fill_value=0)
        out = pd.DataFrame({
            "code": counts.index,
            "response": [LIKERT_LABELS[int(i)] for i in counts.index],
            "count": counts.values
        })
        out["percent_of_valid_responses"] = (out["count"] / out["count"].sum() * 100).round(1)
        out.to_csv(OUT / f"{col}_distribution.csv", index=False)

    # Open-ended responses are exported only as entered. Review and redact identifiers
    # before sharing any extracts or quotations.
    open_cols = ["main_barrier_text", "adoption_support_text", "care_efficiency_text"]
    present = [c for c in open_cols if c in df.columns]
    if present:
        text_df = df[["response_id"] + present].copy()
        text_df.to_csv(OUT / "open_responses_for_secure_coding.csv", index=False)
        print("NOTE: Review open-text responses for identifying details before sharing or quoting.")

    # A simple figure for record method, if available.
    if "record_method" in df.columns:
        s = df["record_method"].astype(str).str.strip()
        s = s[s != ""]
        if not s.empty:
            counts = s.value_counts()
            ax = counts.plot(kind="bar")
            ax.set_title("Reported record-keeping method among respondents")
            ax.set_xlabel("Record-keeping method")
            ax.set_ylabel("Number of respondents")
            plt.tight_layout()
            plt.savefig(OUT / "record_method_distribution.png", dpi=160)
            plt.close()

    print(f"Analysis complete. Outputs saved to: {OUT}")
    print("Interpret results only after checking sample eligibility, missing data, and study design.")
    print("Do not generalize beyond the sampled participants/sites.")

if __name__ == "__main__":
    main()
