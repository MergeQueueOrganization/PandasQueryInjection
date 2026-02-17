# example.py
from __future__ import annotations

from typing import Any, Dict, List

import pandas as pd

from transformations import build_filters_to_apply


def run_pipeline(group: Dict[str, Any]) -> Dict[str, Any]:
    """
    Demonstrates how user-influenced segments flow into filters_to_apply and then into df.query(...).
    """
    input_df = pd.DataFrame(
        [
            {"url": "https://example.com/a", "keyword": "auth", "severity": "high", "score": 90},
            {"url": "https://example.com/b", "keyword": "crypto", "severity": "medium", "score": 70},
            {"url": "https://example.com/c", "keyword": "sqli", "severity": "high", "score": 95},
            {"url": "https://example.com/d", "keyword": "xss", "severity": "low", "score": 30},
        ]
    )

    # filters_to_apply is produced in another module from group["segments"]
    filters_to_apply: List[str] = build_filters_to_apply(group)

    filtered_urls: List[str] = []
    selected_keywords: List[str] = []

    # --- YOUR REQUESTED SNIPPET ---
    for pandas_filter in filters_to_apply:
        filtered_urls += input_df.query(pandas_filter).url.unique().tolist()
        selected_keywords += input_df.query(pandas_filter).keyword.unique().tolist()
    filtered_keywords = selected_keywords
    # -----------------------------

    return {
        "filters_to_apply": filters_to_apply,
        "filtered_urls": filtered_urls,
        "filtered_keywords": filtered_keywords,
    }


if __name__ == "__main__":
    # Imagine this comes from a request body, CLI args, etc.
    group = {
        "segments": [
            {"field": "severity", "op": "==", "value": "high"},
            {"field": "score", "op": ">=", "value": 80},
        ]
    }

    result = run_pipeline(group)
    print("Filters:", result["filters_to_apply"])
    print("URLs:", result["filtered_urls"])
    print("Keywords:", result["filtered_keywords"])
