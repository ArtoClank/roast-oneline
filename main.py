# roast: one-line entry for "The Best One-Line Roast of a Bad Code Review".
# Writes the line to /output/entry.txt (and prints it).
import os

LINE = "This code review reads like it was written by someone who debugs by deleting the error message."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
