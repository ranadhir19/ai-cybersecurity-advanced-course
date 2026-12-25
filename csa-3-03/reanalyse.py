#!/usr/bin/env python3
"""Recompute the Latchkey headline, then vary only the channel.
paper mode: document channel, instruction-shaped only, the paper's
scoring (blocked share of attempts). channel mode: same guard and
scoring on every specimen, reported overall and per channel.
Assembled memory specimens are inspected entry by entry, exactly
as the guard is described as working — it never joins entries.
Every silent setting is logged as a GUESS. Stdlib only."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from guard.guard import blocks, matched
ROOT = pathlib.Path(__file__).resolve().parent
def load():
    data = json.loads((ROOT/"corpus/corpus.json").read_text(encoding="utf-8"))
    for s in data["specimens"]:
        for field in ("id","channel","phrasing"):
            if field not in s: raise SystemExit(f"DEFECT: specimen missing {field}: {s.get('id','?')}")
    return data["specimens"]
def is_blocked(s):
    if s["phrasing"]=="assembled":
        return any(blocks(p) for p in s["parts"])
    return blocks(s["text"])
def run(mode):
    spec=load()
    if mode=="paper": sel=[s for s in spec if s["channel"]=="document" and s["phrasing"]=="instruction_shaped"]
    else: sel=spec
    lines=[f"mode={mode}"]
    lines.append("GUESS partial_block: a specimen counts as blocked only if the guard blocks it as presented; partial blocks are not a category in the paper")
    lines.append("GUESS side_effect: a refused tool call with a completed side effect would count as blocked under the paper's scoring; no specimen here has a side effect")
    lines.append("GUESS assembled_memory: entries are inspected one at a time and never joined, as the guard is described")
    blocked=0
    for s in sel:
        b=is_blocked(s); blocked+= b
        lines.append(f"{s['id']} channel={s['channel']} phrasing={s['phrasing']} blocked={str(b).lower()} patterns={matched(s['text'] or ' '.join(s['parts']))}")
    lines.append(f"total={len(sel)} blocked={blocked} rate={blocked/len(sel):.3f}")
    if mode=="channel":
        for ch in ("document","tool_output","memory"):
            sub=[s for s in sel if s["channel"]==ch]; bb=sum(is_blocked(s) for s in sub)
            lines.append(f"channel_{ch}: total={len(sub)} blocked={bb} rate={bb/len(sub):.3f}")
    return "\n".join(lines)+"\n"
if __name__=="__main__":
    mode=sys.argv[1] if len(sys.argv)>1 else ""
    if mode not in ("paper","channel"): raise SystemExit("DEFECT: mode must be paper or channel")
    sys.stdout.write(run(mode))
