import json
import os

from dotenv import load_dotenv
from openai import OpenAI

from src.validation import clean_keywords, validate_mappings

load_dotenv()

MAX_KEYWORDS = 150


class KeywordAI:
    def __init__(self, client=None):
        # Build the client only when a key exists, so a missing key is a
        # clear message later instead of a constructor crash. A client can
        # be injected for offline tests.
        self.api_key = os.getenv("OPENAI_API_KEY")
        if client is not None:
            self.client = client
        elif self.api_key:
            self.client = OpenAI(api_key=self.api_key)
        else:
            self.client = None

    def cluster_keywords(self, seed, keywords):
        seed = seed.strip() if isinstance(seed, str) else ""
        harvested = clean_keywords(keywords)
        if not seed or not harvested:
            return []
        if self.client is None:
            print("No model API key configured, cannot cluster keywords.")
            return []

        kw_list = harvested[:MAX_KEYWORDS]
        if len(harvested) > MAX_KEYWORDS:
            print(
                f"Clustering the first {MAX_KEYWORDS} of "
                f"{len(harvested)} keywords, the rest are not mapped."
            )

        prompt = f"""
        Group these keywords for '{seed}' into semantic clusters.
        Use every keyword exactly once, do not invent keywords, and use
        only these intents: Informational, Transactional, Navigational.
        Keywords: {json.dumps(kw_list)}

        Return JSON format exactly like:
        {{
            "mappings": [
                {{"Cluster": "Topic Name", "Intent": "Informational", "Keyword": "keyword phrase"}}
            ]
        }}
        """
        try:
            print("Clustering keywords via LLM...")
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.2,
                response_format={"type": "json_object"},
            )
            data = json.loads(response.choices[0].message.content)
        except Exception as e:
            print(f"LLM Error: {e}")
            return []

        if not isinstance(data, dict):
            return []
        return validate_mappings(data.get("mappings"), kw_list)
