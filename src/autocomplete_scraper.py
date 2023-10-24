import asyncio
import aiohttp
import xml.etree.ElementTree as ET
import urllib.parse
import string

class AutocompleteScraper:
    def __init__(self):
        self.base_url = "http://suggestqueries.google.com/complete/search?output=toolbar&hl=en&q="
        self.headers = {"User-Agent": "Mozilla/5.0"}

    async def fetch_suggestions(self, session, query):
        url = self.base_url + urllib.parse.quote(query)
        try:
            async with session.get(url, headers=self.headers, timeout=5) as response:
                if response.status == 200:
                    text = await response.text()
                    root = ET.fromstring(text)
                    suggestions = [s.get('data') for s in root.iter('suggestion') if s.get('data')]
                    return suggestions
                return []
        except Exception as e:
            return []

    async def alphabet_soup(self, seed_keyword):
        print(f"Running alphabet soup for '{seed_keyword}'...")
        # To avoid being blocked, we will use a small delay between requests or limit concurrency
        queries = [seed_keyword] + [f"{seed_keyword} {char}" for char in string.ascii_lowercase]
        
        results = set()
        
        async with aiohttp.ClientSession() as session:
            tasks = []
            for q in queries:
                tasks.append(self.fetch_suggestions(session, q))
                
            # Run concurrently
            completed = await asyncio.gather(*tasks)
            
            for res in completed:
                results.update(res)
                
        return list(results)

    def scrape(self, seed_keyword):
        # Wrapper to run the async loop
        return asyncio.run(self.alphabet_soup(seed_keyword))
