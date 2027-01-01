"""Offline tests: no live scraper call and no real model call."""

import asyncio
import json
import os
import sys
import types


def _stub_missing(name, **attrs):
    try:
        __import__(name)
    except ImportError:
        module = types.ModuleType(name)
        for key, value in attrs.items():
            setattr(module, key, value)
        sys.modules[name] = module


class _FakeSession:
    async def __aenter__(self):
        return self

    async def __aexit__(self, *args):
        return False


_stub_missing("aiohttp", ClientSession=_FakeSession)
_stub_missing("dotenv", load_dotenv=lambda *args, **kwargs: None)
_stub_missing("openai", OpenAI=object)

from src.autocomplete_scraper import AutocompleteScraper  # noqa: E402
from src.keyword_ai import KeywordAI  # noqa: E402


def test_scraper_empty_seed_makes_no_requests():
    assert AutocompleteScraper().scrape("   ") == []


def test_scraper_returns_sorted_deduped_suggestions():
    scraper = AutocompleteScraper()
    assert scraper.base_url.startswith("https://")

    async def fake_fetch(session, query, semaphore=None):
        return [" Indoor  Plants ", "indoor plants", "buy indoor plants"]

    scraper.fetch_suggestions = fake_fetch
    assert asyncio.run(scraper.alphabet_soup("indoor plants")) == [
        "buy indoor plants",
        "Indoor Plants",
    ]


class _FakeCompletions:
    def create(self, **kwargs):
        payload = {
            "mappings": [
                {
                    "Cluster": "Care",
                    "Intent": "Informational",
                    "Keyword": "how to water indoor plants",
                },
                {
                    "Cluster": "Invented",
                    "Intent": "Informational",
                    "Keyword": "never harvested",
                },
            ]
        }
        message = types.SimpleNamespace(content=json.dumps(payload))
        return types.SimpleNamespace(choices=[types.SimpleNamespace(message=message)])


def test_cluster_keywords_validates_model_output():
    client = types.SimpleNamespace(
        chat=types.SimpleNamespace(completions=_FakeCompletions())
    )
    ai = KeywordAI(client=client)
    rows = ai.cluster_keywords(
        "Indoor Plants", ["how to water indoor plants", "buy indoor plants"]
    )
    assert rows == [
        {
            "Cluster": "Care",
            "Intent": "Informational",
            "Keyword": "how to water indoor plants",
        }
    ]


def test_missing_api_key_is_a_clean_empty_result(monkeypatch=None):
    saved = os.environ.pop("OPENAI_API_KEY", None)
    try:
        ai = KeywordAI()
        assert ai.client is None
        assert ai.cluster_keywords("Indoor Plants", ["indoor plants"]) == []
    finally:
        if saved is not None:
            os.environ["OPENAI_API_KEY"] = saved
