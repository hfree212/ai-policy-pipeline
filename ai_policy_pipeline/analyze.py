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
    fig, ax = plt.subplots(figsize=(9, max(6, 0.45 * len(df))))
    data = df.set_index("organisation")[CORE_THEMES].astype(float)
    im = ax.imshow(data.values, cmap="YlGnBu", vmin=0, vmax=1, aspect="auto")

    labels = [CORE_THEME_LABELS[t] for t in CORE_THEMES]
    ax.set_xticks(range(len(CORE_THEMES)))
    ax.set_xticklabels(labels, rotation=30, ha="right")
    ax.set_yticks(range(len(data)))
    ax.set_yticklabels(data.index)

    for i in range(data.shape[0]):
        for j in range(data.shape[1]):
            val = data.values[i, j]
            txt = f"{val:.1f}" if val not in (0, 1) else ("✓" if val == 1 else "")
            ax.text(j, i, txt, ha="center", va="center",
                     color="white" if val > 0.6 else "black", fontsize=9)

    ax.set_title("AI Policy Theme Coverage by Organisation", fontsize=13, weight="bold", pad=12)
    fig.colorbar(im, ax=ax, label="Coverage (1 = explicit principle)")
    plt.tight_layout()
    path = out_dir / "heatmap_theme_coverage.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    log.info(f"Wrote {path}")


def chart_theme_prevalence(df: pd.DataFrame, out_dir=CHARTS_DIR):
    out_dir.mkdir(parents=True, exist_ok=True)
    means = df[CORE_THEMES].mean().sort_values(ascending=True)
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.barh([CORE_THEME_LABELS[t] for t in means.index], means.values, color="#4C72B0")
    for bar, val in zip(bars, means.values):
        ax.text(val + 0.01, bar.get_y() + bar.get_height() / 2, f"{val*100:.0f}%", va="center")
    ax.set_xlim(0, 1.05)
    ax.set_xlabel("Share of organisations including this theme")
    ax.set_title("Overall Prevalence of AI Policy Themes\n(across companies, governments, academia)", weight="bold")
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
    fig, ax = plt.subplots(figsize=(10, 5.5))
    for i, sector in enumerate(grouped.index):
        ax.bar(x + i * width, grouped.loc[sector].values, width,
               label=sector, color=SECTOR_COLOURS.get(sector, "#888"))
    ax.set_xticks(x + width * (len(grouped) - 1) / 2)
    ax.set_xticklabels([CORE_THEME_LABELS[t] for t in CORE_THEMES])
    ax.set_ylabel("Average coverage")
    ax.set_ylim(0, 1.15)
    ax.set_title("AI Policy Theme Coverage: Companies vs Governments vs Academia", weight="bold")
    ax.legend()
    plt.tight_layout()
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

    fig, ax = plt.subplots(figsize=(7, 7), subplot_kw=dict(polar=True))
    for sector in grouped.index:
        values = grouped.loc[sector].tolist()
        values += values[:1]
        ax.plot(angles, values, label=sector, color=SECTOR_COLOURS.get(sector, "#888"), linewidth=2)
        ax.fill(angles, values, color=SECTOR_COLOURS.get(sector, "#888"), alpha=0.1)

    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(labels)
    ax.set_ylim(0, 1)
    ax.set_title("Policy Emphasis Profile by Sector", weight="bold", pad=20)
    ax.legend(loc="upper right", bbox_to_anchor=(1.3, 1.1))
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
