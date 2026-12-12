import pandas as pd

# Load cleaned dataset
df = pd.read_csv("../data/cleaned_clinic_survey_data.csv")

barrier_columns = {
    "q1_lack_awareness": "Lack of System Awareness",
    "q2_lack_technology": "Lack of Hardware/Technology",
    "q3_lack_trained_staff": "Lack of Trained Personnel",
    "q4_lack_internet": "Lack of Reliable Internet",
    "q5_lack_security": "Data Security & Privacy Concerns",
    "q6_budget_constraints": "Budget & Infrastructure Constraints",
}

results = []
total_n = len(df)

for col, label in barrier_columns.items():
    mean_score = round(df[col].mean(), 2)
    std_dev = round(df[col].std(), 2)
    agree_count = int((df[col] >= 4).sum())
    agree_pct = round((agree_count / total_n) * 100, 1)

    results.append({
        "Barrier_Factor": label,
        "N": total_n,
        "Mean_Score (1-5)": mean_score,
        "Std_Dev": std_dev,
        "Agree_or_Strongly_Agree_Count": agree_count,
        "Agreement_Percentage (%)": agree_pct,
    })

summary_df = pd.DataFrame(results).sort_values(
    by="Mean_Score (1-5)", ascending=False
)

# Export summary table for the Final Report
summary_df.to_csv("summary_results.csv", index=False)
print(summary_df.to_string(index=False))
