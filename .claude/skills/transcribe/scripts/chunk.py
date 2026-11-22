# chunk.py <captions.json>: group caption snippets into ~25s chunks that end at a sentence end, one "[mm:ss] text" line each.
import json, sys
snips = json.load(open(sys.argv[1]))
if snips and isinstance(snips[0], list): snips = snips[0]   # the CLI wraps one list per video
def ts(s): s = int(s); return f"{s//3600}:{s%3600//60:02d}:{s%60:02d}" if s >= 3600 else f"{s//60:02d}:{s%60:02d}"
start, buf = None, []
for s in snips:
    if start is None: start = s["start"]
    buf.append(s["text"].replace("\n", " "))
    took = s["start"] + s.get("duration", 0) - start
    if (took >= 25 and buf[-1].rstrip().endswith((".", "?", "!"))) or took >= 45:
        print(f"[{ts(start)}] {' '.join(buf)}"); start, buf = None, []
if buf: print(f"[{ts(start)}] {' '.join(buf)}")
