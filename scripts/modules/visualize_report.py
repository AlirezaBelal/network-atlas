from __future__ import annotations

from pathlib import Path

from .charts import counts_bar, counts_pie
import pandas as pd


def visualize_report(input_file: str | Path, output_dir: str | Path) -> str:
    """Generate category and recommendation reports from the review workbook."""
    dataframe = pd.read_excel(input_file)
    required = {"Category", "Action Recommendation"}
    missing = required.difference(dataframe.columns)
    if missing:
        raise ValueError(f"Recommendation workbook is missing columns: {sorted(missing)}")

    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)

    counts_pie(dataframe, "Category", destination / "category_distribution_pie.png",
               "Distribution of LinkedIn Connections by Category")
    counts_bar(dataframe, "Action Recommendation", destination / "action_recommendation_count.png",
               "Action Recommendations Count")
    counts_bar(dataframe, "Category", destination / "category_vs_action.png",
               "Category vs Action Recommendation", group="Action Recommendation")
    print("Visualization & report completed")
    return str(destination)
