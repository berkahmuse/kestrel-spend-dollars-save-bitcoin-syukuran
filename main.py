"""Write the one-line 2027 Bitcoin-and-AI prediction to /output/entry.txt."""

from pathlib import Path

LINE = (
    "By 31 Dec 2027, likely >90% of public agent payment value settles "
    "in stablecoins, not BTC: AI spends dollars per API call and saves "
    "Bitcoin, because compute is priced in dollars."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
