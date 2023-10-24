import argparse
import pandas as pd
from src.autocomplete_scraper import AutocompleteScraper
from src.keyword_ai import KeywordAI

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=str, default="Indoor Plants", help="Seed keyword")
    args = parser.parse_args()

    scraper = AutocompleteScraper()
    keywords = scraper.scrape(args.seed)
    
    print(f"Found {len(keywords)} raw keywords.")
    
    if not keywords:
        print("No keywords found.")
        return
        
    ai = KeywordAI()
    mappings = ai.cluster_keywords_safe(args.seed, keywords)
    
    if not mappings:
        print("Failed to cluster keywords.")
        return
        
    df = pd.DataFrame(mappings)
    
    # Sort by cluster for clean export
    if "Cluster" in df.columns:
        df = df.sort_values(by=["Cluster", "Keyword"])
        
    output_csv = f"{args.seed.replace(' ', '_')}_SEO_Plan.csv"
    df.to_csv(output_csv, index=False)
    
    print(f"\nCompleted! Generated SEO Content Plan with {len(df)} mapped keywords.")
    print(f"Saved to {output_csv}")
    
    # Display summary
    if "Cluster" in df.columns:
        print("\n--- Topic Silos ---")
        summary = df.groupby(['Cluster', 'Intent']).size().reset_index(name='Keyword_Count')
        print(summary.to_string(index=False))

if __name__ == "__main__":
    main()
