"""Mirror of zhuyansen/agent-skills-hub ops/slop-runs/score_slop.py surface+facts
scoring (MIT-licensed upstream, verbatim logic, no judge API — the judge runs as a separate agent).
Usage: python score_selfeval.py INPUT.md REWRITE.md en
"""

import json
import re
import sys
from pathlib import Path

EN_TELLS = [
    "delve",
    "tapestry",
    "testament",
    "navigate",
    "landscape",
    "crucial",
    "vital",
    "robust",
    "seamless",
    "leverage",
    "foster",
    "realm",
    "embark",
    "beacon",
    "symphony",
    "intricate",
    "pivotal",
    "ever-evolving",
    "in today's",
    "it's important to note",
    "moreover",
    "furthermore",
    "ultimately",
    "not just",
    "more than just",
]
FACTS = [r"186,000", r"\b11\b", r"\b8 hours\b|\bevery 8\b|eight hours"]
STORY_FACTS = [
    "Mara",
    "Elise",
    "Thomas",
    "Bellwether Light",
    "Admiral",
    "twenty-seven years|27 years",
]


def surface(text: str) -> dict:
    hits = {}
    n = 0
    for w in EN_TELLS:
        c = len(re.findall(r"\b" + re.escape(w) + r"\b", text, re.I))
        if c:
            hits[w] = c
        n += c
    return {
        "tells": n,
        "tell_hits": hits,
        "em_dashes": text.count("—"),
        "words": len(text.split()),
    }


def facts_post(text: str) -> str:
    return f"{sum(bool(re.search(p, text)) for p in FACTS)}/{len(FACTS)}"


def facts_story(text: str) -> str:
    return f"{sum(bool(re.search(p, text)) for p in STORY_FACTS)}/{len(STORY_FACTS)}"


def main() -> None:
    src, rew, kind = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
    o, r = src.read_text(encoding="utf-8"), rew.read_text(encoding="utf-8")
    out = {
        "before": surface(o),
        "after": surface(r),
        "facts": facts_post(r) if kind == "post" else facts_story(r),
        "pct_words_changed": round(
            abs(len(r.split()) - len(o.split())) / max(1, len(o.split())) * 100, 1
        ),
    }
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
