"""
Central configuration for the AI Policy Pipeline.

Edit SOURCES to add/remove organisations to scrape.
Edit THEMES to change which governance themes are tracked and which
keyword stems count as a mention of each.
"""

from pathlib import Path

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
OUTPUT_DIR = ROOT_DIR / "outputs"
CHARTS_DIR = OUTPUT_DIR / "charts"
WORDCLOUDS_DIR = CHARTS_DIR / "wordclouds"

RAW_SCRAPE_CSV = OUTPUT_DIR / "raw_scrape.csv"
CURATED_CSV = DATA_DIR / "policy_themes.csv"
COMPARISON_TABLE_MD = OUTPUT_DIR / "comparison_table.md"

# ---------------------------------------------------------------------------
# Scraping
# ---------------------------------------------------------------------------
USER_AGENT = "AIPolicyResearchBot/1.0 (+research use; contact: you@example.com)"
REQUEST_DELAY_SECONDS = 2.0
REQUEST_TIMEOUT = 15

# (organisation, sector, region, url)
# sector in {"Company", "Government", "NGO/IGO"}
SOURCES = [
    ("Google",               "Company",    "US",     "https://ai.google/principles/"),
    ("Microsoft",            "Company",    "US",     "https://www.microsoft.com/en-us/ai/responsible-ai"),
    ("IBM",                  "Company",    "US",     "https://www.ibm.com/topics/ai-ethics"),
    ("Amazon (AWS)",         "Company",    "US",     "https://aws.amazon.com/machine-learning/responsible-ai/"),
    ("OpenAI",               "Company",    "US",     "https://openai.com/safety/"),
    ("Anthropic",            "Company",    "US",     "https://www.anthropic.com/responsible-scaling-policy"),
    ("OECD",                 "Government", "Intl.",  "https://oecd.ai/en/ai-principles"),
    ("European Commission",  "Government", "EU",     "https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai"),
    ("UK Government (DSIT)", "Government", "UK",     "https://www.gov.uk/government/publications/ai-regulation-a-pro-innovation-approach"),
    ("NIST (US)",            "Government", "US",     "https://www.nist.gov/itl/ai-risk-management-framework"),
    ("UNESCO",                "NGO/IGO",   "Intl.",  "https://www.unesco.org/en/artificial-intelligence/recommendation-ethics"),
    ("Partnership on AI",    "NGO/IGO",    "Intl.",  "https://partnershiponai.org/"),
]

# ---------------------------------------------------------------------------
# Themes: theme -> list of regex keyword-stems (case-insensitive)
# ---------------------------------------------------------------------------
THEMES = {
    "Transparency":              [r"transparen", r"explainab", r"interpretab", r"disclos"],
    "Accountability":             [r"accountab", r"auditab", r"liabilit", r"governance structure"],
    "Fairness / Bias":            [r"fairness", r"unfair bias", r"discrimination", r"non-discrimina", r"equitab"],
    "Safety":                     [r"\bsafety\b", r"harm reduction", r"safe and secure", r"risk of harm"],
    "Robustness / Reliability":   [r"robust", r"reliab", r"resilien"],
    "Privacy / Data protection":  [r"privacy", r"data protection", r"personal data", r"confidential"],
    "Human oversight":            [r"human oversight", r"human-in-the-loop", r"human control", r"human review"],
    "Risk management":            [r"risk management", r"risk assessment", r"risk mitigat"],
    "Sustainability":             [r"sustainab", r"environmental impact", r"carbon"],
    "Inclusiveness / Equity":     [r"inclusiv", r"accessib", r"underrepresented", r"marginali"],
}

# Themes used for the curated presence matrix + word clouds. These columns match
# the theme data in data/policy_themes.csv and are kept in the same order as
# the theme definitions in THEMES so the charts render the full set.
THEME_COLUMN_MAP = {
    "Transparency": "transparency",
    "Accountability": "accountability",
    "Fairness / Bias": "fairness",
    "Safety": "safety",
    "Robustness / Reliability": "robustness",
    "Privacy / Data protection": "privacy",
    "Human oversight": "human_oversight",
    "Risk management": "risk_management",
    "Sustainability": "sustainability",
    "Inclusiveness / Equity": "inclusiveness_equity",
}
CORE_THEMES = list(THEME_COLUMN_MAP.values())
CORE_THEME_LABELS = {
    "fairness": "Fairness /\nBias",
    "robustness": "Robustness /\nReliability",
    "transparency": "Transparency",
    "accountability": "Accountability",
    "privacy": "Privacy",
    "safety": "Safety",
    "human_oversight": "Human\nOversight",
    "risk_management": "Risk\nManagement",
    "sustainability": "Sustainability",
    "inclusiveness_equity": "Inclusiveness /\nEquity",
}

SECTOR_COLOURS = {"Company": "#4C72B0", "Government": "#DD8452", "Academia": "#55A868"}
THEME_COLOURMAPS = {
    "Transparency": "Blues",
    "Accountability": "Oranges",
    "Fairness / Bias": "Greens",
    "Privacy / Data protection": "Purples",
    "Safety": "Reds",
    "Robustness / Reliability": "YlOrBr",
    "Human oversight": "BuPu",
    "Risk management": "YlGn",
    "Sustainability": "Greens",
    "Inclusiveness / Equity": "PuRd",
}
