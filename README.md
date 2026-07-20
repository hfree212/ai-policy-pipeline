# AI Policy Pipeline

Scrapes, codes, and visualises how companies, governments, and NGOs frame
AI/data-science governance themes (transparency, fairness, accountability,
privacy, safety, robustness...) in their published policies.

```
ai-policy-pipeline/
├── ai_policy_pipeline/
│   ├── config.py          # sources, themes, keyword patterns, colours — edit this first
│   ├── scraper.py         # live web scraper + keyword theme counter
│   ├── theme_corpus.py    # qualitative "what they mean by it" notes per org/theme
│   ├── analyze.py         # quantitative charts (heatmap, bar, radar)
│   ├── wordclouds.py      # per-theme word clouds + comparison table
│   └── pipeline.py        # CLI entrypoint tying it all together
├── data/
│   └── policy_themes.csv  # curated seed dataset (18 orgs, hand-coded from source docs)
├── notebooks/
│   └── ai_policy_analysis.ipynb   # interactive walkthrough, same pipeline
├── outputs/                # generated charts/CSVs land here (gitignored)
├── tests/
│   └── test_pipeline.py
├── requirements.txt
└── setup.py
```

## Install

```bash
git clone <your-repo-url>
cd ai-policy-pipeline
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pip install -e .          # optional: gives you the `ai-policy-pipeline` CLI command
```

## Run

```bash
# Build the four quantitative charts from the curated dataset
python -m ai_policy_pipeline.pipeline analyze

# Build the six theme word clouds + markdown comparison table
python -m ai_policy_pipeline.pipeline wordclouds

# Both of the above in one go
python -m ai_policy_pipeline.pipeline all

# Also live-scrape the SOURCES list in config.py first (needs real internet
# access to the target sites — company/government pages, not just PyPI)
python -m ai_policy_pipeline.pipeline all --scrape

# Or, after `pip install -e .`:
ai-policy-pipeline all --scrape
```

Everything lands in `outputs/`:
- `outputs/charts/*.png` — heatmap, prevalence bar, sector comparison, radar
- `outputs/charts/wordclouds/*.png` — one word cloud per theme
- `outputs/comparison_table.md` — org-by-org "how they frame it" table
- `outputs/raw_scrape.csv` — only if you ran with `--scrape`

## Jupyter

`notebooks/ai_policy_analysis.ipynb` runs the same pipeline interactively,
cell by cell, with the charts rendered inline — useful for exploring the
data or presenting findings without touching the CLI.

## Extending it

- **Add organisations**: append rows to `data/policy_themes.csv` (0/1 per
  theme + source), or add a URL to `SOURCES` in `config.py` to have
  `scraper.py` fetch and keyword-count it live.
- **Add themes**: add an entry to `THEMES` in `config.py` (regex keyword
  stems) for the quantitative scraper, and to `CORE_THEMES`/
  `CORE_THEME_LABELS` plus `theme_corpus.py` if you want it to show up in
  the heatmap/radar/word clouds too.
- **Swap in your own qualitative notes**: `theme_corpus.py` is plain
  Python dicts of short phrases — replace or extend with your own reading
  notes on any organisation's policy page.

## Data provenance & limitations

- The curated dataset (`data/policy_themes.csv`) is hand-coded from the
  organisations' own published AI-principles pages, government frameworks,
  and a peer-reviewed comparative survey (Baker & Xiang, 2023, *"Explainable
  AI is Responsible AI"*, arXiv:2312.01555) that had already systematically
  compared six major tech companies against eight national AI frameworks.
- Live scraping via `scraper.py` uses simple keyword-stem counting as a
  coarse proxy for theme emphasis — it can't distinguish a passing mention
  from a binding commitment. Treat counts as a starting point for closer
  reading, not a final verdict.
- Policy pages change; re-run periodically if you're tracking drift.
- `scraper.py` respects `robots.txt` and rate-limits requests — it's built
  for a curated list of official policy pages, not bulk crawling.

## Tests

```bash
pip install pytest
pytest tests/
```
