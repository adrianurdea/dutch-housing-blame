# Dutch Housing Blame

Who gets blamed for the Dutch housing crisis? Comparing Dutch- and English-language Reddit communities (2024–2026).

Group 20 · *The Social Web* · Vrije Universiteit Amsterdam, 2026

## Research question
Who do people blame for the Dutch housing crisis online, and do Dutch-language and
English-language communities blame different actors?

## Approach
1. **Data collection and extraction.** All posts and comments from r/thenetherlands and r/Netherlands between
   January 2024 and October 2026, downloaded week by week from the Arctic Shift API (3.1 million comments).
2. **Cleaning and filtering.** Removed deleted comments and bots, replaced usernames with salted hashes, kept only
   housing-related comments with a bilingual keyword list (113,592 comments), and detected the language of each comment.
3. **Who gets blamed?** Which actors (government, landlords, expats, asylum seekers, ...) each community mentions and
   blames, checked with a small human annotation.
4. **How do they talk about it?** The tone of the comments, measured with a multilingual sentiment model that we
   compared against human labels first.
5. **Are they really two communities?** How many people are active in both subreddits, and whether Dutch and
   international users talk to each other or past each other.
6. **What does the platform reward?** Which comments get upvoted and which get removed in each community.

## Repository structure
| Path | Contents |
|---|---|
| `notebooks/` | Analysis notebooks, one per part of the project |
| `scripts/collect.py` | Data collection from the Arctic Shift API |
| `scripts/score_tone.py` | Sentiment scoring of the housing comments |
| `requirements/` | Python dependencies (`base.txt`, exact versions in `lock.txt`, extra for sentiment in `sentiment.txt`) |
| `data/` | Datasets (not in the repository) |
| `annotation/` | Annotation codebook |
| `figures/` | Figures |
