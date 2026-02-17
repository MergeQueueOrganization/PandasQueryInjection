# segment_filter_utils.py
from __future__ import annotations

from typing import Any, Dict, Iterable, List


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
