# example_merged.py
from __future__ import annotations

from typing import Any, Dict, Iterable, List

import pandas as pd


# ----------------------------
# segment_filter_utils.py logic
# ----------------------------
def process_segment_filters(segments: Iterable[Dict[str, Any]]) -> List[Dict[str, str]]:
    """
    DELIBERATELY INSECURE EXAMPLE.

    Takes "segments" (coming from a function input somewhere upstream) and produces
    a list of dicts with "segment_filters" strings.

    Each returned "segment_filters" value is intended to be fed into pandas.DataFrame.query(...).

    Expected segment example:
      {"field": "severity", "op": "==", "value": "high"}

    This implementation is unsafe because it concatenates untrusted pieces into a query string.
    """
    parsed: List[Dict[str, str]] = []

    for seg in segments:
        field = str(seg.get("field", ""))
        op = str(seg.get("op", "=="))
        value = seg.get("value", "")

        # Naive quoting for strings; still unsafe.
        if isinstance(value, str):
            value_expr = f'"{value}"'
        else:
            value_expr = str(value)

        # VULNERABILITY: user-controlled values are concatenated into an expression string.
        # This string will later be passed to DataFrame.query(...).
        query_expr = f"{field} {op} {value_expr}"

        parsed.append({"segment_filters": query_expr})

    return parsed


# --------------------------
# transformations.py logic
# --------------------------
def build_filters_to_apply(group: Dict[str, Any]) -> List[str]:
    """
    Builds filters_to_apply from group["segments"] using process_segment_filters(...).
    Matches the snippet you requested.
    """
    filters_to_apply: List[str] = []

    # --- YOUR REQUESTED SNIPPET ---
    if group["segments"]:
        filters_to_apply = [
            parsed_segment_filter["segment_filters"]
            for parsed_segment_filter in process_segment_filters(
                group["segments"]
            )
        ]
    # -----------------------------

    return filters_to_apply


# ---------------------
# example.py main logic
# ---------------------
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

    # filters_to_apply is produced (conceptually) in another module from group["segments"]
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
    # Imagine this comes from a request body, CLI args, etc. (i.e., end-user controlled)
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
