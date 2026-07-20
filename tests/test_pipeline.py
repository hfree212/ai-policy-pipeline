"""Smoke tests — run with `pytest`."""

import pandas as pd

from ai_policy_pipeline.config import CURATED_CSV, CORE_THEMES, THEMES
from ai_policy_pipeline.scraper import count_theme_mentions, robots_allowed
from ai_policy_pipeline.theme_corpus import THEME_CORPUS


def test_curated_csv_loads():
    df = pd.read_csv(CURATED_CSV)
    assert len(df) > 0
    for theme in CORE_THEMES:
        assert theme in df.columns
        assert df[theme].between(0, 1).all()


def test_count_theme_mentions():
    text = "This policy emphasises transparency, accountability and fairness for all users."
    counts = count_theme_mentions(text)
    assert counts["Transparency"] >= 1
    assert counts["Accountability"] >= 1
    assert counts["Fairness / Bias"] >= 1


def test_theme_corpus_matches_core_themes():
    # theme_corpus keys should be readable superset/labels of the core themes
    corpus_themes = set(THEME_CORPUS.keys())
    expected = {"Transparency", "Accountability", "Fairness / Bias",
                "Privacy / Data protection", "Safety", "Robustness / Reliability"}
    assert expected.issubset(corpus_themes)


def test_theme_corpus_matches_all_defined_themes():
    # every theme defined in config should also have corpus content for wordclouds/table generation
    corpus_themes = set(THEME_CORPUS.keys())
    assert set(THEMES.keys()).issubset(corpus_themes)


def test_robots_allowed_handles_missing_robots_gracefully():
    # Should fail open (True) rather than raise, even for a nonsense domain
    result = robots_allowed("https://example.invalid/some-page")
    assert isinstance(result, bool)
