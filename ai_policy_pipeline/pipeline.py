"""
pipeline.py
===========
Single entrypoint for the whole AI Policy Pipeline.

Usage:
    python -m ai_policy_pipeline.pipeline scrape      # live-scrape SOURCES -> outputs/raw_scrape.csv
    python -m ai_policy_pipeline.pipeline analyze      # build charts from data/policy_themes.csv
    python -m ai_policy_pipeline.pipeline wordclouds   # build theme word clouds + comparison table
    python -m ai_policy_pipeline.pipeline all          # analyze + wordclouds (skips live scrape by default)
    python -m ai_policy_pipeline.pipeline all --scrape # also live-scrape first

Or, once installed (`pip install -e .`):
    ai-policy-pipeline all
"""

import argparse
import logging

from . import scraper, analyze, wordclouds
from .config import CURATED_CSV, RAW_SCRAPE_CSV, CHARTS_DIR, WORDCLOUDS_DIR, COMPARISON_TABLE_MD

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
log = logging.getLogger(__name__)


def cmd_scrape(args):
    src = scraper.load_sources_csv(args.sources) if args.sources else scraper.SOURCES
    results = scraper.scrape_all(src, delay=args.delay)
    scraper.write_csv(results, RAW_SCRAPE_CSV)


def cmd_analyze(args):
    use_raw = getattr(args, "use_raw", False)
    input_path = RAW_SCRAPE_CSV if use_raw else CURATED_CSV
    analyze.run_all(input_path, CHARTS_DIR)


def cmd_wordclouds(args):
    wordclouds.run_all(out_dir=WORDCLOUDS_DIR, table_path=COMPARISON_TABLE_MD)


def cmd_all(args):
    if args.scrape:
        cmd_scrape(args)
    cmd_analyze(args)
    cmd_wordclouds(args)
    log.info("Pipeline complete. See ./outputs/")


def build_parser():
    parser = argparse.ArgumentParser(prog="ai-policy-pipeline", description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    p_scrape = sub.add_parser("scrape", help="Live-scrape policy pages")
    p_scrape.add_argument("--sources", help="CSV with organisation,sector,region,url columns")
    p_scrape.add_argument("--delay", type=float, default=2.0)
    p_scrape.set_defaults(func=cmd_scrape)

    p_analyze = sub.add_parser("analyze", help="Build quantitative charts")
    p_analyze.add_argument("--use-raw", action="store_true",
                            help="Use outputs/raw_scrape.csv instead of the curated dataset")
    p_analyze.set_defaults(func=cmd_analyze)

    p_wc = sub.add_parser("wordclouds", help="Build theme word clouds + comparison table")
    p_wc.set_defaults(func=cmd_wordclouds)

    p_all = sub.add_parser("all", help="Run analyze + wordclouds (optionally scrape first)")
    p_all.add_argument("--scrape", action="store_true", help="Also live-scrape before analyzing")
    p_all.add_argument("--sources", help="CSV with organisation,sector,region,url columns (with --scrape)")
    p_all.add_argument("--delay", type=float, default=2.0)
    p_all.set_defaults(func=cmd_all)

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
