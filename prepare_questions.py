#!/usr/bin/env python3
"""
Filters the jwolle1/jeopardy_clue_dataset TSV to questions from Season 38+
(air date >= 2021-09-01), boosts geography questions 3x, and outputs
questions.json for the web app.

Usage:
  1. Download combined_season1-41.tsv from:
     https://github.com/jwolle1/jeopardy_clue_dataset/releases/tag/v41
  2. Place it in this directory
  3. Run: python3 prepare_questions.py

Column mapping (jwolle1 TSV → questions.json):
  TSV 'answer'     → JSON 'question'  (the clue prompt shown to contestants)
  TSV 'question'   → JSON 'answer'    (the correct response)
  TSV 'category'   → JSON 'category'
  TSV 'clue_value' → JSON 'value'
  TSV 'air_date'   → JSON 'air_date'
"""

import csv
import json
import random
import sys
from datetime import date

INPUT_FILE = "combined_season1-41.tsv"
OUTPUT_FILE = "questions.json"
CUTOFF_DATE = date(2021, 9, 1)
GEO_CAP = 300
OTHER_CAP = 4900

# Keywords that indicate a geography category
GEO_KEYWORDS = [
    "geography", "world capitals", "capitals", "countries", "continents",
    "rivers", "mountains", "oceans", "states", "cities", "nations",
    "flags", "borders", "islands", "lakes", "maps", "europe", "africa",
    "asia", "americas", "middle east", "south america", "north america",
    "around the world", "world geography", "u.s. geography", "us geography",
]

def is_geography(category: str) -> bool:
    cat = category.lower()
    return any(kw in cat for kw in GEO_KEYWORDS)

def parse_date(date_str: str):
    """Parse YYYY-MM-DD date string, return date or None."""
    try:
        return date.fromisoformat(date_str.strip())
    except (ValueError, AttributeError):
        return None

def clean_value(val: str) -> int:
    """Parse clue_value integer field; return 0 if absent or non-numeric."""
    try:
        return int(val)
    except (ValueError, TypeError):
        return 0

def main():
    try:
        f = open(INPUT_FILE, newline="", encoding="utf-8")
    except FileNotFoundError:
        print(f"Error: '{INPUT_FILE}' not found.", file=sys.stderr)
        print("Download it from: https://github.com/jwolle1/jeopardy_clue_dataset/releases/tag/v41", file=sys.stderr)
        sys.exit(1)

    geo_questions = []
    other_questions = []

    print(f"Reading {INPUT_FILE}...")
    with f:
        reader = csv.DictReader(f, delimiter="\t")
        for row in reader:
            air_date = parse_date(row.get("air_date", ""))
            if air_date is None or air_date < CUTOFF_DATE:
                continue

            # In jwolle1 TSV: 'answer' = clue prompt, 'question' = correct response
            clue_text = row.get("answer", "").strip()
            correct_response = row.get("question", "").strip()
            category = row.get("category", "").strip()

            # Skip incomplete or placeholder rows
            if (not clue_text or not correct_response or not category or
                    clue_text == "=" or correct_response == "=" or category == "="):
                continue

            entry = {
                "category": category,
                "question": clue_text,        # clue prompt
                "answer": correct_response,   # correct response
                "value": clean_value(row.get("clue_value", "0")),
                "air_date": row.get("air_date", "").strip(),
            }

            if is_geography(category):
                geo_questions.append(entry)
            else:
                other_questions.append(entry)

    print(f"Found {len(geo_questions)} geography questions, {len(other_questions)} other questions")

    random.shuffle(geo_questions)
    random.shuffle(other_questions)

    output = {
        "geography": geo_questions[:GEO_CAP],
        "other": other_questions[:OTHER_CAP],
    }

    with open(OUTPUT_FILE, "w", encoding="utf-8") as out:
        json.dump(output, out, ensure_ascii=False)

    print(f"Wrote {OUTPUT_FILE} ({len(output['geography'])} geo, {len(output['other'])} other)")

if __name__ == "__main__":
    main()
