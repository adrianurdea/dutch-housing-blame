"""Score the tone of all housing comments with a multilingual sentiment model.

Takes ~2 hours on a laptop CPU, so notebook 03 loads the result instead of re-running it.
Progress is saved every 5,000 comments; a restarted run continues where it stopped.

Usage (from the project root): python scripts/score_tone.py
"""

from pathlib import Path

import pandas as pd
import torch
from transformers import pipeline

MODEL = "cardiffnlp/twitter-xlm-roberta-base-sentiment"
DATA_PROC = Path("data/processed")
PARTS = DATA_PROC / "tone_parts"
CHUNK = 5000

torch.set_num_threads(max(1, (torch.get_num_threads() or 1) * 2))
PARTS.mkdir(parents=True, exist_ok=True)

comments = pd.read_parquet(DATA_PROC / "comments_housing.parquet", columns=["id", "text"])
clf = pipeline("text-classification", model=MODEL, truncation=True, max_length=128, top_k=None, device=-1)

for start in range(0, len(comments), CHUNK):
    part = PARTS / f"{start:06d}.parquet"
    if part.exists():
        continue
    chunk = comments.iloc[start:start + CHUNK]
    out = clf(chunk["text"].str.slice(0, 1500).tolist(), batch_size=32)
    scores = pd.DataFrame([{d["label"].lower(): d["score"] for d in row} for row in out])
    scores.insert(0, "id", chunk["id"].to_numpy())
    scores.to_parquet(part, index=False)
    print(f"{start + len(chunk):,} / {len(comments):,}", flush=True)

tone = pd.concat([pd.read_parquet(p) for p in sorted(PARTS.glob("*.parquet"))], ignore_index=True)
tone["sentiment"] = tone[["negative", "neutral", "positive"]].idxmax(axis=1)
tone["polarity"] = tone["positive"] - tone["negative"]
tone.to_parquet(DATA_PROC / "tone.parquet", index=False)
print("done:", len(tone), "comments")
