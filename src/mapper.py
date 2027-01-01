import argparse

import pandas as pd

from src.autocomplete_scraper import AutocompleteScraper
from src.keyword_ai import KeywordAI
from src.validation import clean_keywords, csv_safe_rows, safe_output_filename


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=str, default="Indoor Plants", help="Seed keyword")
    args = parser.parse_args()
    seed = args.seed.strip()
    if not seed:
        print("Seed keyword is empty.")
        return

    scraper = AutocompleteScraper()
    keywords = clean_keywords(scraper.scrape(seed))

    print(f"Found {len(keywords)} keywords after cleaning duplicates.")

    if not keywords:
        print("No keywords found.")
        return

    ai = KeywordAI()
    mappings = ai.cluster_keywords(seed, keywords)

    if not mappings:
        print("Failed to cluster keywords.")
        return

    unmapped = len(keywords) - len(mappings)
    if unmapped > 0:
        print(f"{unmapped} harvested keywords were not mapped and are not in the CSV.")

    # Validated rows always carry Cluster, Intent, and Keyword, and cells
    # are made spreadsheet safe before export.
    df = pd.DataFrame(csv_safe_rows(mappings), columns=["Cluster", "Intent", "Keyword"])
    df = df.sort_values(by=["Cluster", "Keyword"])

    output_csv = safe_output_filename(seed)
    df.to_csv(output_csv, index=False)

    print(f"\nCompleted! Generated SEO Content Plan with {len(df)} mapped keywords.")
    print(f"Saved to {output_csv}")

    print("\n--- Topic Silos ---")
    summary = df.groupby(["Cluster", "Intent"]).size().reset_index(name="Keyword_Count")
    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()
