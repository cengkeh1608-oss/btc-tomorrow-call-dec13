import os

ENTRY = (
    "BTC closes Dec 11: $48,939 (51,078-0.5x4,278): core CPI 0.26%+ 13:30Z "
    "holds Jan hike odds at 70% post-4.6% dots; longs flush <$49,100. "
    "Dead >$50,430 hourly."
)


def check_gate(text):
    if not (1 <= len(text) <= 160):
        raise ValueError(f"entry length {len(text)} outside gate 1-160")
    if not text.strip():
        raise ValueError("entry is only white space")
    text.encode("utf-8")


def main():
    check_gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
