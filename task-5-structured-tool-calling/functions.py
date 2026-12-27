"""The three tools. Plain Python, no LLM needed."""
import re
from collections import Counter

STOPWORDS = set("a an the and or but of to in on at for with is are was were be been it "
                "this that as by from has have had not no its their".split())
KEYWORDS = set("failure fault leak overheating vibration replaced repaired shutdown "
               "downtime recommend recommended urgent damage damaged".split())


def calculate_downtime(hours: float, cost_per_hour: float) -> dict:
    return {"total_cost": round(hours * cost_per_hour, 2)}


def estimate_repair_cost(parts_cost: float, labor_cost: float) -> dict:
    return {"repair_cost": round(parts_cost + labor_cost, 2)}


def generate_summary(report_text: str, max_sentences: int = 3) -> dict:
    """Extractive summary: keep the highest-scoring sentences in their original order."""
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", report_text.strip()) if s.strip()]
    tokenised = [[w for w in re.findall(r"[a-z]+", s.lower()) if w not in STOPWORDS]
                 for s in sentences]
    freq = Counter(w for words in tokenised for w in words)

    def score(i):
        words = tokenised[i]
        if not words:
            return 0
        return sum(freq[w] + (3 if w in KEYWORDS else 0) for w in words) / len(words)

    best = sorted(sorted(range(len(sentences)), key=score, reverse=True)[:max_sentences])
    return {"summary": " ".join(sentences[i] for i in best)}
