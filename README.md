# Jeopardy Practice

A browser-based Jeopardy study tool. 50 clues per session, 20 seconds each, with geography weighted 3× more often. Tracks your performance by category over time.

**[Play it live →](https://joshhirschland.com/jeopardy)** *(or run locally — see setup below)*

---

## Features

- 50-question sessions drawn from a shuffled question pool
- 20-second countdown timer per clue with visual ring
- Geography questions appear 3× more often (great for test prep)
- Session save/resume — close the tab and pick up where you left off
- Category performance tracking across sessions
- Cheat detection (paste events, focus loss, suspiciously fast long answers)
- Dispute system — contest a flagged answer if you think it was legitimate
- Confetti on a perfect score 🎉
- No server required — runs entirely in the browser

## Setup

This app requires a `questions.json` file that is **not included** in this repo (the source dataset is ~50MB and belongs to a third-party project).

### Getting the question data

1. Download `combined_season1-41.tsv` from the [jeopardy_clue_dataset releases](https://github.com/jwolle1/jeopardy_clue_dataset/releases/tag/v41)
2. Place it in this folder alongside `prepare_questions.py`
3. Run the prep script:
   ```bash
   python3 prepare_questions.py
   ```
4. This generates `questions.json` — open `index.html` and you're ready

### Running locally

```bash
# Option 1: Open directly
open index.html

# Option 2: Serve it (recommended to avoid fetch() restrictions)
python3 -m http.server
# then visit http://localhost:8000
```

## How It Works

All game logic, stats, and session state live in a single `index.html` file. No build step, no dependencies, no backend. Stats persist in `localStorage`.

The question pool is split into `geography` and `other` buckets at prep time. Each session draws from both, with geography weighted 3×.

## Bring Your Own Questions

The `prepare_questions.py` script expects a TSV with columns matching the jwolle1 dataset format. If you have a different question source, you can adapt the script — the app just needs a `questions.json` with this shape:

```json
{
  "geography": [
    { "category": "WORLD CAPITALS", "question": "This city...", "answer": "Paris" }
  ],
  "other": [
    { "category": "POP CULTURE", "question": "...", "answer": "..." }
  ]
}
```

## License

MIT
