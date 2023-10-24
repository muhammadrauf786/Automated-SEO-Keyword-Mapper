# Automated SEO Keyword Mapper

A complete content strategy generator for SEO Managers. Give it a single seed keyword, and it will programmatically mine Google's Autocomplete API using an "alphabet soup" strategy. It then feeds the raw, unstructured long-tail keywords into an LLM to group them into semantic topic clusters and determine search intent (Informational, Transactional). 

## Features
- **Alphabet Soup Mining:** Utilizes `asyncio` to concurrently scrape Google Suggest (`a-z`), rapidly generating hundreds of long-tail keywords in seconds.
- **Semantic Topic Silos:** Uses an LLM to intelligently group disconnected keywords into parent topic clusters (Pillars) and child articles.
- **Intent Analysis:** Automatically labels the intent of the cluster.
- **Pandas Export:** Outputs a clean, hierarchical CSV ready for content writers.

## Setup & Installation
1. Ensure Python 3.9+ is installed.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set your environment variables in `.env`:
   ```text
   OPENAI_API_KEY=sk-...
   ```

## Usage
Run the pipeline via CLI:
```bash
python -m src.mapper --seed "Indoor Plants"
```
