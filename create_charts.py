
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

project = Path.home() / "ai_jobs_project"
data_dir = project / "data"
charts_dir = project / "charts"
charts_dir.mkdir(exist_ok=True)

charts = {
    "salary_by_year.csv": {
        "x": "work_year",
        "y": "average_salary_usd",
        "title": "Average Salary by Year",
        "file": "salary_by_year.png",
    },
    "salary_by_experience.csv": {
        "x": "experience_level_label",
        "y": "average_salary_usd",
        "title": "Average Salary by Experience Level",
        "file": "salary_by_experience.png",
    },
    "salary_by_employment.csv": {
        "x": "employment_type_label",
        "y": "average_salary_usd",
        "title": "Average Salary by Employment Type",
        "file": "salary_by_employment.png",
    },
    "salary_by_work_mode.csv": {
        "x": "work_mode",
        "y": "average_salary_usd",
        "title": "Average Salary by Work Mode",
        "file": "salary_by_work_mode.png",
    },
    "salary_by_role_family.csv": {
        "x": "role_family",
        "y": "average_salary_usd",
        "title": "Average Salary by Role Family",
        "file": "salary_by_role_family.png",
    },
}

for csv_file, config in charts.items():
    path = data_dir / csv_file

    if not path.exists():
        print(f"CSV not found: {csv_file}")
        continue

    df = pd.read_csv(path)
    print(f"\n{csv_file} columns: {list(df.columns)}")

    if config["x"] not in df.columns or config["y"] not in df.columns:
        print(f"Column names do not match for {csv_file}. Skipping.")
        continue

    df[config["y"]] = pd.to_numeric(df[config["y"]], errors="coerce")
    df = df.dropna(subset=[config["x"], config["y"]])

    plt.figure(figsize=(10, 6))
    plt.bar(df[config["x"]].astype(str), df[config["y"]])
    plt.title(config["title"])
    plt.xlabel(config["x"].replace("_", " ").title())
    plt.ylabel("Average Salary (USD)")
    plt.xticks(rotation=35, ha="right")
    plt.tight_layout()

    output = charts_dir / config["file"]
    plt.savefig(output, dpi=150)
    plt.close()
    print(f"Created: {output}")

print("\nChart generation finished.")
