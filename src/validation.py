"""Pure validation helpers for harvested keywords and model mappings.

No network, model, or spreadsheet dependency lives here, so every rule can
be tested offline. The model is treated as untrusted input: a mapping row
only survives if its keyword was actually harvested, its cluster is a
non-empty label, and its intent is one of the named values.
"""

import re

ALLOWED_INTENTS = ("Informational", "Transactional", "Navigational")

_WHITESPACE = re.compile(r"\s+")
_UNSAFE_FILENAME = re.compile(r"[^A-Za-z0-9]+")
_FORMULA_PREFIXES = ("=", "+", "-", "@", "\t", "\r")


def _clean_text(value):
    if not isinstance(value, str):
        return ""
    return _WHITESPACE.sub(" ", value).strip()


def clean_keywords(keywords):
    """Return harvested keywords cleaned and deduplicated.

    Case and spacing variants of the same phrase count once, keeping the
    first cleaned form seen. Non-string and empty entries are dropped.
    """
    cleaned = []
    seen = set()
    for keyword in keywords or []:
        text = _clean_text(keyword)
        key = text.casefold()
        if not text or key in seen:
            continue
        seen.add(key)
        cleaned.append(text)
    return cleaned


def validate_mappings(mappings, keywords):
    """Keep only mapping rows that match a harvested keyword exactly once.

    Invented keywords, duplicate rows, empty clusters, and intents outside
    ALLOWED_INTENTS are dropped. Surviving rows carry the harvested form
    of the keyword and exactly the Cluster, Intent, and Keyword keys.
    """
    harvested = {text.casefold(): text for text in clean_keywords(keywords)}
    rows = []
    used = set()
    if not isinstance(mappings, list):
        return rows
    for row in mappings:
        if not isinstance(row, dict):
            continue
        keyword = harvested.get(_clean_text(row.get("Keyword")).casefold())
        cluster = _clean_text(row.get("Cluster"))
        intent = _clean_text(row.get("Intent")).title()
        if keyword is None or keyword.casefold() in used:
            continue
        if not cluster or intent not in ALLOWED_INTENTS:
            continue
        used.add(keyword.casefold())
        rows.append({"Cluster": cluster, "Intent": intent, "Keyword": keyword})
    return rows


def safe_output_filename(seed):
    """Build a CSV filename from a seed that cannot escape the folder."""
    stem = _UNSAFE_FILENAME.sub("_", _clean_text(seed)).strip("_")
    return f"{stem or 'keywords'}_SEO_Plan.csv"


def csv_safe_rows(rows):
    """Prefix spreadsheet formula cells so a CSV reader shows plain text."""
    safe = []
    for row in rows or []:
        safe_row = {}
        for key, value in row.items():
            text = value if isinstance(value, str) else str(value)
            if text.startswith(_FORMULA_PREFIXES):
                text = "'" + text
            safe_row[key] = text
        safe.append(safe_row)
    return safe
