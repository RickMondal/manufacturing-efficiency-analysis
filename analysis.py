import math
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# Analyst contact: 23f2000340@ds.study.iitm.ac.in
TARGET_RATE = 90
DATA_PATH = Path("data/efficiency_2024.csv")
OUTPUT_DIR = Path("figures")
OUTPUT_DIR.mkdir(exist_ok=True)


def load_data(path: Path) -> pd.DataFrame:
    frame = pd.read_csv(path)
    frame["quarter"] = pd.Categorical(frame["quarter"], categories=["Q1", "Q2", "Q3", "Q4"], ordered=True)
    frame = frame.sort_values("quarter")
    return frame


def summarize(frame: pd.DataFrame) -> pd.Series:
    avg_eff = frame["efficiency_rate"].mean()
    delta = TARGET_RATE - avg_eff
    qoq_change = frame["efficiency_rate"].diff()
    improvements = qoq_change.dropna().gt(0).sum()
    declines = qoq_change.dropna().lt(0).sum()
    return pd.Series(
        {
            "average_efficiency": round(avg_eff, 2),
            "gap_to_target": round(delta, 2),
            "quarters_improved": int(improvements),
            "quarters_declined": int(declines),
        }
    )


def plot(frame: pd.DataFrame, output_path: Path) -> None:
    sns.set_theme(style="whitegrid", context="talk")
    plt.figure(figsize=(10, 6))
    ax = sns.lineplot(data=frame, x="quarter", y="efficiency_rate", marker="o", linewidth=2.5, color="#1d4ed8")
    ax.axhline(TARGET_RATE, color="#ef4444", linestyle="--", linewidth=2, label="Industry target (90)")
    for quarter, value in zip(frame["quarter"], frame["efficiency_rate"]):
        ax.text(quarter, value + 0.8, f"{value:.2f}", ha="center", va="bottom", fontsize=11)
    ax.set_ylim(60, 95)
    ax.set_ylabel("Equipment Efficiency (%)")
    ax.set_xlabel("Quarter (2024)")
    ax.set_title("Quarterly Equipment Efficiency vs. Industry Target")
    ax.legend()
    plt.tight_layout()
    plt.savefig(output_path, dpi=300)
    plt.close()


def main() -> None:
    frame = load_data(DATA_PATH)
    stats = summarize(frame)
    plot(frame, OUTPUT_DIR / "efficiency_trend.png")

    print("=== Manufacturing Efficiency Summary ===")
    for key, value in stats.items():
        print(f"{key.replace('_', ' ').title()}: {value}")


if __name__ == "__main__":
    main()
