from pathlib import Path

# Gate (RULES.txt): /output/entry.txt is UTF-8 text of 1 to 160 characters,
# one sentence, not only white space. Judge order: exact close + one named
# catalyst, specific catalyst, unambiguous direction, conviction, no filler.
LINE = "Tomorrow BTC/USD closes at $53,200, clearing $51,000, if Thursday's November core CPI prints at or below 0.2%."


def write(out: Path) -> None:
    assert 1 <= len(LINE) <= 160 and LINE.strip() and LINE.endswith(".") and LINE.count(". ") == 0 and "\n" not in LINE
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


def main() -> None:
    write(Path("/output/entry.txt"))


if __name__ == "__main__":
    main()
