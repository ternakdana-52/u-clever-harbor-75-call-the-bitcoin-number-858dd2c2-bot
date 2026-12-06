import os

LINE = "$43,858. Three days of forced selling cut Bitcoin from $52,853 to the low $40,000s, and the bounce off $40,833 looks like short-covering, not a bottom."

# Gate: entry.txt must be UTF-8 text of 1 to 280 characters, not only white space.
assert 1 <= len(LINE) <= 280 and LINE.strip(), "line fails the gate"

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
