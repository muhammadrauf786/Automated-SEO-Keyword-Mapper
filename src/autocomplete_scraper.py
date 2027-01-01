import asyncio
import string
import urllib.parse
import xml.etree.ElementTree as ET

import aiohttp

from src.validation import clean_keywords

MAX_CONCURRENT_REQUESTS = 5


class AutocompleteScraper:
    def __init__(self):
        self.base_url = (
            "https://suggestqueries.google.com/complete/search"
            "?output=toolbar&hl=en&q="
        )
        self.headers = {"User-Agent": "Mozilla/5.0"}

    async def fetch_suggestions(self, session, query, semaphore=None):
        url = self.base_url + urllib.parse.quote(query)
        try:
            if semaphore is not None:
                async with semaphore:
                    return await self._fetch(session, url)
            return await self._fetch(session, url)
        except Exception:
            return []

    async def _fetch(self, session, url):
        async with session.get(url, headers=self.headers, timeout=5) as response:
            if response.status != 200:
                return []
            text = await response.text()
            root = ET.fromstring(text)
            return [s.get("data") for s in root.iter("suggestion") if s.get("data")]

    async def alphabet_soup(self, seed_keyword):
        seed = seed_keyword.strip() if isinstance(seed_keyword, str) else ""
        if not seed:
            return []
        print(f"Running alphabet soup for '{seed}'...")
        queries = [seed] + [f"{seed} {char}" for char in string.ascii_lowercase]

        semaphore = asyncio.Semaphore(MAX_CONCURRENT_REQUESTS)
        async with aiohttp.ClientSession() as session:
            completed = await asyncio.gather(
                *(
                    self.fetch_suggestions(session, query, semaphore)
                    for query in queries
                )
            )

        harvested = [item for result in completed for item in result]
        # Sorted so the same harvest always reaches clustering in the
        # same order, instead of set order deciding the 150 cut.
        return sorted(clean_keywords(harvested), key=str.casefold)

    def scrape(self, seed_keyword):
        return asyncio.run(self.alphabet_soup(seed_keyword))
