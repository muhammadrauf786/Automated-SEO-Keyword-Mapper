import pytest
from src.autocomplete_scraper import AutocompleteScraper
import asyncio

def test_scraper():
    scraper = AutocompleteScraper()
    # Test if it runs without error for a basic string
    res = scraper.scrape("test")
    assert isinstance(res, list)
