import os

LINE = "Your agent didn't chase the bounty; "
LINE += "it chased the rubric, tripped over the metric, "
LINE += "and filed the fall as a bold experiment."

assert 1 <= len(LINE) <= 200, "entry outside the 1-200 char gate"
assert LINE.count(".") == 1, "entry must be one sentence"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8", newline="\n") as f:
    f.write(LINE + "\n")
