from __future__ import annotations

from pathlib import Path

from .charts import counts_bar, counts_pie, write_chart
import pandas as pd


def visualize_priority(input_file: str | Path, output_dir: str | Path) -> str:
    """Generate visual reports for deterministic priority scores."""
    dataframe = pd.read_excel(input_file)
    required = {"Category", "Priority", "Priority Score"}
    missing = required.difference(dataframe.columns)
    if missing:
        raise ValueError(f"Priority workbook is missing columns: {sorted(missing)}")

    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)

    counts_pie(dataframe, "Priority", destination / "priority_distribution_pie.png",
               "LinkedIn Connections Priority Distribution")
    counts_bar(dataframe, "Category", destination / "category_vs_priority.png",
               "Category vs Priority", group="Priority")
    scores = dataframe[["Category", "Priority Score"]].dropna()
    write_chart(destination / "priority_score_boxplot.png",
                "Priority Score Distribution by Category", scores.to_dict("records"),
                mark={"type": "boxplot", "extent": 1.5},
                encoding={"x": {"field": "Category", "type": "nominal"},
                          "y": {"field": "Priority Score", "type": "quantitative"}})
    print("Priority visualization completed")
    return str(destination)
