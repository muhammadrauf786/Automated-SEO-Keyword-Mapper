import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class KeywordAI:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def cluster_keywords(self, seed, keywords):
        if not keywords:
            return []
            
        if not self.client.api_key:
            return [
                {"Cluster": "Care Guides", "Intent": "Informational", "Keyword": keywords[0]},
                {"Cluster": "Buying", "Intent": "Transactional", "Keyword": keywords[-1]}
            ]
            
        # Truncate list to fit in token limit (e.g., top 150)
        kw_list = keywords[:150]
        
        prompt = f"""
        You are an SEO Strategist. Group the following keywords related to '{seed}' into semantic topic clusters (Pillar Pages).
        Also, determine the search intent (Informational, Transactional, Navigational) for each cluster.
        
        Keywords:
        {json.dumps(kw_list)}
        
        Return exactly a JSON array of objects with keys: "Cluster", "Intent", and "Keyword".
        Each object represents one keyword mapped to its cluster and intent.
        Example: [{{"Cluster": "Indoor Plant Care", "Intent": "Informational", "Keyword": "how to water indoor plants"}}]
        """
        
        try:
            print("Clustering keywords via LLM...")
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.2,
                response_format={"type": "json_object"}
            )
            data = json.loads(response.choices[0].message.content)
            
            # OpenAI JSON mode requires an object, so we adjust to expect an object with a list inside
            # Fallback if prompt above returned just array inside an object
            for key, val in data.items():
                if isinstance(val, list):
                    return val
            return []
        except Exception as e:
            print(f"LLM Error: {e}")
            return []

    def cluster_keywords_safe(self, seed, keywords):
        # Safer prompt enforcing an object return
        kw_list = keywords[:150]
        prompt = f"""
        Group these keywords for '{seed}' into semantic clusters.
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
                response_format={"type": "json_object"}
            )
            data = json.loads(response.choices[0].message.content)
            return data.get("mappings", [])
        except Exception as e:
            print(f"LLM Error: {e}")
            return []
