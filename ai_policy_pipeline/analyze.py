"""
analyze.py
==========
Loads the theme-coverage dataset (data/policy_themes.csv, either curated
by hand or produced by scraper.py) and produces summary charts:

  1. Heatmap: organisation x theme coverage
  2. Bar chart: overall theme prevalence
  3. Grouped bar: sector-level average coverage per theme
  4. Radar chart: Company vs Government vs Academia profile comparison

CLI:
    python -m ai_policy_pipeline.analyze
    python -m ai_policy_pipeline.analyze --input data/policy_themes.csv
"""

import argparse
import logging

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.style.use("seaborn-v0_8-whitegrid")
plt.rcParams.update({
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "axes.edgecolor": "#333333",
    "axes.grid": True,
    "grid.color": "#e8e8e8",
    "grid.linestyle": "--",
    "font.size": 10,
    "axes.titlesize": 14,
    "axes.labelsize": 11,
    "xtick.labelsize": 10,
    "ytick.labelsize": 10,
})

from .config import (
    CURATED_CSV, CHARTS_DIR, CORE_THEMES, CORE_THEME_LABELS, SECTOR_COLOURS,
)

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
log = logging.getLogger(__name__)


def load_data(path=CURATED_CSV) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["type_group"] = df["type"].replace({"IGO/Government": "Government"})
    return df


def chart_heatmap(df: pd.DataFrame, out_dir=CHARTS_DIR):
    out_dir.mkdir(parents=True, exist_ok=True)
    data = df.set_index("organisation")[CORE_THEMES].astype(float)
    fig, ax = plt.subplots(figsize=(10, max(6, 0.5 * len(df))))
    im = ax.imshow(data.values, cmap="YlGnBu", vmin=0, vmax=1, aspect="auto")

    labels = [CORE_THEME_LABELS[t] for t in CORE_THEMES]
    ax.set_xticks(range(len(CORE_THEMES)))
    ax.set_xticklabels(labels, rotation=35, ha="right")
    ax.set_yticks(range(len(data)))
    ax.set_yticklabels(data.index)
    ax.set_ylabel("")
    ax.set_xlabel("")

    ax.set_facecolor("#fafafa")
    ax.set_title("AI Policy Theme Coverage by Organisation", weight="bold", pad=16)
    ax.grid(False)

    for i in range(data.shape[0]):
        for j in range(data.shape[1]):
            val = data.values[i, j]
            txt = "✓" if val == 1 else ("0" if val == 0 else f"{val:.1f}")
            ax.text(j, i, txt, ha="center", va="center",
                    color="white" if val > 0.6 else "#222222", fontsize=9)

    cb = fig.colorbar(im, ax=ax, label="Coverage (1 = explicit principle)")
    cb.outline.set_edgecolor("#333333")
    cb.ax.yaxis.set_tick_params(color="#333333")
    plt.tight_layout()
    path = out_dir / "heatmap_theme_coverage.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    log.info(f"Wrote {path}")


def chart_theme_prevalence(df: pd.DataFrame, out_dir=CHARTS_DIR):
    out_dir.mkdir(parents=True, exist_ok=True)
    means = df[CORE_THEMES].mean().sort_values(ascending=True)
    fig, ax = plt.subplots(figsize=(9, 5.5))
    colors = plt.cm.Blues(np.linspace(0.45, 0.85, len(means)))
    bars = ax.barh([CORE_THEME_LABELS[t] for t in means.index], means.values, color=colors, edgecolor="white")
    for bar, val in zip(bars, means.values):
        ax.text(val + 0.01, bar.get_y() + bar.get_height() / 2, f"{val*100:.0f}%", va="center", weight="bold")
    ax.set_xlim(0, 1.05)
    ax.set_xlabel("Share of organisations including this theme")
    ax.set_title("Overall Prevalence of AI Policy Themes\n(across companies, governments, academia)", weight="bold")
    ax.set_axisbelow(True)
    ax.grid(axis="x", color="#ededed")
    plt.tight_layout()
    path = out_dir / "bar_theme_prevalence.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    log.info(f"Wrote {path}")


def chart_sector_comparison(df: pd.DataFrame, out_dir=CHARTS_DIR):
    out_dir.mkdir(parents=True, exist_ok=True)
    grouped = df.groupby("type_group")[CORE_THEMES].mean()
    x = np.arange(len(CORE_THEMES))
    width = 0.8 / max(len(grouped), 1)
    fig, ax = plt.subplots(figsize=(11, 6))
    for i, sector in enumerate(grouped.index):
        values = grouped.loc[sector].values
        ax.bar(x + i * width, values, width,
               label=sector, color=SECTOR_COLOURS.get(sector, "#888"), edgecolor="white", linewidth=0.8)
        for xi, val in zip(x + i * width, values):
            ax.text(xi, val + 0.02, f"{val*100:.0f}%", ha="center", va="bottom", fontsize=9)

    ax.set_xticks(x + width * (len(grouped) - 1) / 2)
    ax.set_xticklabels([CORE_THEME_LABELS[t] for t in CORE_THEMES], rotation=30, ha="right")
    ax.set_ylabel("Average coverage")
    ax.set_ylim(0, 1.15)
    ax.set_title("AI Policy Theme Coverage: Companies vs Governments vs Academia", weight="bold")
    ax.legend(frameon=False, loc="upper center", ncol=len(grouped), bbox_to_anchor=(0.5, 1.12))
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#ededed")
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    path = out_dir / "grouped_bar_sector_comparison.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    log.info(f"Wrote {path}")


def chart_radar(df: pd.DataFrame, out_dir=CHARTS_DIR):
    out_dir.mkdir(parents=True, exist_ok=True)
    grouped = df.groupby("type_group")[CORE_THEMES].mean()
    labels = [CORE_THEME_LABELS[t] for t in CORE_THEMES]
    num_vars = len(labels)
    angles = np.linspace(0, 2 * np.pi, num_vars, endpoint=False).tolist()
    angles += angles[:1]

    fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(polar=True))
    ax.set_facecolor("#fafafa")
    ax.grid(color="#d8d8d8", linestyle="--")
    ax.set_theta_offset(np.pi / 2)
    ax.set_theta_direction(-1)

    for sector in grouped.index:
        values = grouped.loc[sector].tolist()
        values += values[:1]
        ax.plot(angles, values, label=sector, color=SECTOR_COLOURS.get(sector, "#888"), linewidth=2.5)
        ax.fill(angles, values, color=SECTOR_COLOURS.get(sector, "#888"), alpha=0.15)

    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(labels)
    ax.set_ylim(0, 1)
    ax.set_yticks([0.2, 0.4, 0.6, 0.8, 1.0])
    ax.set_yticklabels(["20%", "40%", "60%", "80%", "100%"])
    ax.set_title("Policy Emphasis Profile by Sector", weight="bold", pad=20)
    ax.legend(loc="upper right", bbox_to_anchor=(1.35, 1.05), frameon=False)
    plt.tight_layout()
    path = out_dir / "radar_sector_profile.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    log.info(f"Wrote {path}")


def summary(df: pd.DataFrame) -> str:
    lines = ["=== Summary ===", f"Organisations analysed: {len(df)}"]
    lines.append(df.groupby("type_group").size().to_string())
    lines.append("\nTheme prevalence (share of orgs):")
    lines.append(((df[CORE_THEMES].mean() * 100).round(0).astype(int).astype(str) + "%").to_string())
    return "\n".join(lines)


def run_all(input_path=CURATED_CSV, out_dir=CHARTS_DIR):
    df = load_data(input_path)
    log.info("\n" + summary(df))
    chart_heatmap(df, out_dir)
    chart_theme_prevalence(df, out_dir)
    chart_sector_comparison(df, out_dir)
    chart_radar(df, out_dir)
    return df


def main():
    parser = argparse.ArgumentParser(description="Analyse and visualise AI policy theme coverage.")
    parser.add_argument("--input", default=str(CURATED_CSV))
    parser.add_argument("--out-dir", default=str(CHARTS_DIR))
    args = parser.parse_args()

    from pathlib import Path
    run_all(Path(args.input), Path(args.out_dir))


if __name__ == "__main__":
    main()
