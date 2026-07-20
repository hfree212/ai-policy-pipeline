"""
wordclouds.py
=============
Builds one word cloud per AI-policy theme from theme_corpus.py, surfacing
the vocabulary/emphasis each organisation uses for that theme, plus a
markdown comparison table.

CLI:
    python -m ai_policy_pipeline.wordclouds
"""

import argparse
import logging

import matplotlib.pyplot as plt
from wordcloud import WordCloud

plt.style.use("seaborn-v0_8-white")

from .config import WORDCLOUDS_DIR, COMPARISON_TABLE_MD, THEME_COLOURMAPS
from .theme_corpus import THEME_CORPUS

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
log = logging.getLogger(__name__)

# Generic words that would dominate every cloud without adding meaning.
STOPWORDS_EXTRA = {
    "named", "directly", "core", "principle", "framework", "discussed",
    "explicitly", "framing", "treated", "term", "terminology", "given",
}


def build_wordcloud(theme: str, org_phrases: dict, out_dir=WORDCLOUDS_DIR):
    out_dir.mkdir(parents=True, exist_ok=True)
    text = " ".join(org_phrases.values())
    wc = WordCloud(
        width=1200, height=700,
        background_color="white",
        colormap=THEME_COLOURMAPS.get(theme, "viridis"),
        stopwords=set(WordCloud().stopwords) | STOPWORDS_EXTRA,
        collocations=True,
        max_words=80,
        prefer_horizontal=0.9,
        contour_width=1,
        contour_color="#444444",
    ).generate(text)

    fig, ax = plt.subplots(figsize=(12, 7))
    fig.patch.set_facecolor("white")
    ax.imshow(wc, interpolation="bilinear")
    ax.axis("off")
    ax.set_title(f'"{theme}" — what organisations actually mean by it', fontsize=14, weight="bold", pad=12)
    plt.tight_layout()

    safe_name = theme.lower().replace(" / ", "_").replace(" ", "_")
    path = out_dir / f"wordcloud_{safe_name}.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    log.info(f"Wrote {path}")
    return path


def build_comparison_table(corpus=THEME_CORPUS, out_path=COMPARISON_TABLE_MD):
    out_path.parent.mkdir(parents=True, exist_ok=True)
    lines = ["# What Each Theme Actually Means, By Source\n"]
    lines.append(
        "Paraphrased from each organisation's published AI policy material "
        "(not verbatim quotes). Blank = not clearly addressed in that theme's framing.\n"
    )
    for theme, orgs in corpus.items():
        lines.append(f"\n## {theme}\n")
        lines.append("| Organisation | How they frame it |")
        lines.append("|---|---|")
        for org, phrase in orgs.items():
            lines.append(f"| {org} | {phrase.capitalize()} |")
    out_path.write_text("\n".join(lines))
    log.info(f"Wrote {out_path}")


def run_all(corpus=THEME_CORPUS, out_dir=WORDCLOUDS_DIR, table_path=COMPARISON_TABLE_MD):
    for theme, org_phrases in corpus.items():
        build_wordcloud(theme, org_phrases, out_dir)
    build_comparison_table(corpus, table_path)


def main():
    parser = argparse.ArgumentParser(description="Generate theme word clouds and comparison table.")
    parser.add_argument("--out-dir", default=str(WORDCLOUDS_DIR))
    parser.add_argument("--table", default=str(COMPARISON_TABLE_MD))
    args = parser.parse_args()

    from pathlib import Path
    run_all(THEME_CORPUS, Path(args.out_dir), Path(args.table))


if __name__ == "__main__":
    main()
