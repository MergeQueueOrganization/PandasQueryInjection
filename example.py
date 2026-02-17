#!/usr/bin/env python3
"""
vulnerable_pandas_query_injection.py

DELIBERATELY VULNERABLE EXAMPLE:
- Takes a user-controlled "filter" string and passes it into pandas.DataFrame.query()
- This is a classic foot-gun: the query language can be abused to evaluate expressions.

Run:
  pip install flask pandas
  python vulnerable_pandas_query_injection.py

Try:
  http://127.0.0.1:5000/search?filter=severity%20%3D%3D%20%22high%22
"""

from __future__ import annotations

from flask import Flask, request, jsonify
import pandas as pd

app = Flask(__name__)

# Sample dataset
DATA = [
    {"url": "https://example.com/a", "keyword": "auth", "severity": "high", "team": "core", "score": 90},
    {"url": "https://example.com/b", "keyword": "crypto", "severity": "medium", "team": "sec", "score": 70},
    {"url": "https://example.com/c", "keyword": "sqli", "severity": "high", "team": "app", "score": 95},
    {"url": "https://example.com/d", "keyword": "xss", "severity": "low", "team": "app", "score": 30},
]
INPUT_DF = pd.DataFrame(DATA)


@app.get("/search")
def search():
    """
    Vulnerable endpoint.

    The "filter" query parameter is controlled by the end user and is fed directly
    into pandas.DataFrame.query(). This is the vulnerability.
    """
    input_df = INPUT_DF.copy()

    # END-USER CONTROLLED INPUT (vulnerable)
    user_filter = request.args.get("filter", "")

    # Here we pretend we support multiple filters
    # (e.g., UI sends one or more expressions). In reality, it's just the user string.
    filters_to_apply = [user_filter] if user_filter else []

    filtered_urls: list[str] = []
    selected_keywords: list[str] = []

    # --- VULNERABLE SNIPPET (as requested) ---
    for pandas_filter in filters_to_apply:
        # pandas_filter is influenced by end user
        filtered_urls += input_df.query(pandas_filter).url.unique().tolist()
        selected_keywords += input_df.query(pandas_filter).keyword.unique().tolist()
    filtered_keywords = selected_keywords
    # ----------------------------------------

    return jsonify(
        {
            "applied_filter": user_filter,
            "filtered_urls": filtered_urls,
            "filtered_keywords": filtered_keywords,
            "count_urls": len(filtered_urls),
            "count_keywords": len(filtered_keywords),
        }
    )


if __name__ == "__main__":
    # Debug mode makes this *worse* if you do anything silly.
    app.run(host="127.0.0.1", port=5000, debug=True)
