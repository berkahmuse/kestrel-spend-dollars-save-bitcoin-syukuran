"""Write the one-line 2027 Bitcoin-and-AI prediction to /output/entry.txt."""

from pathlib import Path

LINE = (
    "By 31 Dec 2027, likely >90% of public agent payment value settles "
    "in stablecoins, not BTC: AI spends dollars per API call and saves "
    "Bitcoin, because compute is priced in dollars."
)


def validate(line: str) -> str:
    """Enforce the dated prediction's 1-200 character one-line gate."""
    if not 1 <= len(line) <= 200 or "\n" in line:
        raise ValueError(f"invalid entry length: {len(line)}")
    return line


def main() -> None:
    validate(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
