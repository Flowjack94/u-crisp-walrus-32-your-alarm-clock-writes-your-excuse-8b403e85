import os
LINE = "Official statement: I screamed at 6:30, 6:39, and 6:48; he slapped Snooze three times, promoted the pillow to manager, and demoted me to 'that noise in my dream.' — Signed, the clock he muted."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
assert 1 <= len(LINE) <= 200 and LINE.strip() == LINE and chr(10) not in LINE and LINE.endswith("muted.")
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(len(LINE), LINE)
