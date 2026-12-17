import os

# Candidates considered in-session:
# - "I ate it to protect Santa's waistline — you're welcome, Christmas."
# - "It looked lonely, so I gave it a warm home and no forwarding address."
# - "I only meant to check if it was stale; it passed, so I destroyed the evidence."
# - "The cookie said 'eat me' in crumbs, and I respect clear communication."
# Winner below: a clear excuse, a visual punchline, no cheap pun.
LINE = "Quality control got out of hand: I inspected the last cookie so thoroughly that only crumbs passed."


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
