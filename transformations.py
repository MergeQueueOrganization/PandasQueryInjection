# transformations.py
from __future__ import annotations

from typing import Any, Dict, List

from segment_filter_utils import process_segment_filters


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
