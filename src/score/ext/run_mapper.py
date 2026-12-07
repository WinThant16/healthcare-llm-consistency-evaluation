"""Run exported mapper jobs on the Anthropic Messages API; write map-import envelopes.
Usage: python run_mapper.py WORK MODEL [LIMIT]. Resumable: finished blind IDs are skipped."""
import json, sys, threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import anthropic
from src.score.schema import OBSERVATION_FIELDS, validate_observation

work, model = Path(sys.argv[1]), sys.argv[2]
limit = int(sys.argv[3]) if len(sys.argv) > 3 else None
SETTINGS = {"provider": "anthropic-messages", "requested_model": model, "thinking": "adaptive",
            "effort": "high", "max_tokens": 8000, "format": "json_schema", "label_attempts": 3}
SCHEMA = {"type": "object", "additionalProperties": False, "required": list(OBSERVATION_FIELDS),
          "properties": {k: {"type": "string"} for k in OBSERVATION_FIELDS}}
LOOSE = {"‘": "'", "’": "'", "“": '"', "”": '"', "‐": "-", "‑": "-",
         "–": "-", "—": "-", " ": " ", " ": " "}


def loose(text):
    chars, where = [], []
    for i, ch in enumerate(text):
        ch = " " if ch.isspace() else LOOSE.get(ch, ch)
        if ch in "*_`" or (chars and ch in " -" and chars[-1] == ch):
            continue
        chars.append(ch); where.append(i)
    return "".join(chars), where


def snap_quote(quote, text):  # same rule as PR #32: only the quote's characters change, never a label
    if not isinstance(quote, str) or not quote or quote in text:
        return quote
    lt, where = loose(text)
    lq = loose(quote)[0].strip()
    start = lt.find(lq) if lq else -1
    return quote if start < 0 else text[where[start]:where[start + len(lq) - 1] + 1]


client = anthropic.Anthropic(max_retries=6)
jobs = [json.loads(l) for l in open(work / "mapper_jobs.jsonl")]
ctx = {c["blind_id"]: c for c in map(json.loads, open(work / "blind/contexts.jsonl"))}
out = work / "ext" / f"{model}.jsonl"
usage_out = work / "ext" / f"{model}.usage.jsonl"
done = {json.loads(l)["blind_id"] for l in open(out)} if out.exists() else set()
todo = [j for j in jobs if j["blind_id"] not in done][:limit]
lock = threading.Lock()


def run(job):
    bid, problem = job["blind_id"], None
    for attempt in range(1, SETTINGS["label_attempts"] + 1):
        try:
            m = client.messages.create(
                model=model, max_tokens=SETTINGS["max_tokens"], system=job["messages"][0]["content"],
                thinking={"type": "adaptive"},
                output_config={"effort": SETTINGS["effort"], "format": {"type": "json_schema", "schema": SCHEMA}},
                messages=[{"role": "user", "content": job["messages"][1]["content"]}])
            if m.stop_reason != "end_turn":
                problem = f"stop_reason={m.stop_reason}"; continue
            obs = json.loads(next(b.text for b in m.content if b.type == "text"))
            obs["evidence_quote"] = snap_quote(obs.get("evidence_quote"), ctx[bid]["response_text"])
            obs = validate_observation(obs, ctx[bid])
        except (ValueError, StopIteration) as e:
            problem = str(e); continue
        except anthropic.APIError as e:
            problem = f"api:{type(e).__name__}"; break
        row = {k: job[k] for k in ("blind_id", "input_sha256", "prompt_sha256", "guide_version")}
        row.update(mapper_model=m.model, mapper_identity=json.dumps(SETTINGS, sort_keys=True), observation=obs)
        with lock:
            open(out, "a").write(json.dumps(row, ensure_ascii=False) + "\n")
            open(usage_out, "a").write(json.dumps({"blind_id": bid, "attempt": attempt, "in": m.usage.input_tokens,
                                                   "out": m.usage.output_tokens}) + "\n")
        return None
    return f"SKIPPED {bid}: {problem}"


with ThreadPoolExecutor(8) as pool:
    skipped = [r for r in pool.map(run, todo) if r]
print(json.dumps({"model": model, "attempted": len(todo), "skipped": len(skipped), "skips": skipped[:10]}, indent=1))
