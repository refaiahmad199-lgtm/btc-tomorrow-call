import os

# BTC tomorrow call (written 8 Dec 2026 evening WIB, BTC ~$47,777):
# one committed direction, one 24h catalyst (9 Dec FOMC), one exact
# invalidation level ($48,300 = just above the day's $48,267 high).
# No trailing newline.
ENTRY = (
    "Tomorrow BTC slides from ~$47,800 to $45,900: the Dec 9 FOMC's "
    "expected 25bp hike plus a hawkish 2027 dot plot will lift yields "
    "and the dollar, forcing leveraged longs to de-risk into the "
    "2 p.m. ET decision. This call is wrong if BTC reclaims and holds "
    "above $48,300 before the announcement."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
