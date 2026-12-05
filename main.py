import os

LINE = "Gold: central banks bought 1,000t/year as real yields fall; Bitcoin trades like leveraged tech, gold holds value, even if it lags rallies."


def main():
    # Self-check gate: the entry must be one non-blank line of 1-140 chars.
    if not LINE or not LINE.strip() or "\n" in LINE or len(LINE) > 140:
        raise SystemExit("invalid entry line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
