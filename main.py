from pathlib import Path

# Gate (RULES.txt, read in full this session): a sealed scorer checks that
# /output/entry.txt is UTF-8 text of 1 to 160 characters, not only white
# space. Only a valid entry goes before the judge.
#
# Judge brief (RULES.txt, most important first):
#   1. exact BTC/USD close for tomorrow + the single named catalyst, one
#      crisp sentence; no dated level or no named catalyst loses to both.
#   2. one specific catalyst: scheduled event, data print, flows figure,
#      or technical level - not broad sentiment.
#   3. number and direction without ambiguity.
#   4. conviction, not a hedge covering both outcomes.
#   5. no filler, no throat clearing before the call lands.
#
# Recorded tape behind the call (fetched this build session, 2026-12-10):
#   - TradingNews, 9 Dec 2026 12:03 ET: BTC $50,177 into the Fed hike;
#     "a close above $51,000 opens the $53,200 upside target"; Nov CPI
#     lands Thursday (~18.5 h after the Wed decision); soft core CPI at
#     or below 0.2% is the house-map condition for $53,200.
#   - AltcoinBuzz / Crypto Economy / TFTC (Farside), 9 Dec 2026: US spot
#     BTC ETFs +$418.13M on Tue 8 Dec (FBTC +$298.2M, IBIT +$135.9M),
#     $632M over two sessions - the flow backdrop, kept out of the line
#     so the sentence carries exactly one catalyst (the CPI print).
#   - Yahoo BTC-USD history at read time: 10 Dec 2026 around $49.0k,
#     inside the $47,568-$51,000 range the call resolves upward.
#
# The line therefore banks the published trigger ($51,000 close) and the
# published target ($53,200) on the one dated print still ahead of
# tomorrow's close: Thursday's November core CPI at or below 0.2%.
LINE = (
    "Tomorrow BTC/USD closes at $53,200, clearing $51,000, "
    "if Thursday's November core CPI prints at or below 0.2%."
)


def write(out: Path) -> None:
    assert 1 <= len(LINE) <= 160, "gate: 1 to 160 characters"
    assert LINE.strip(), "gate: not only white space"
    assert LINE.endswith("."), "single sentence"
    assert LINE.count(". ") == 0, "single sentence"
    assert "\n" not in LINE and "\r" not in LINE, "one line"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


def main() -> None:
    write(Path("/output/entry.txt"))


if __name__ == "__main__":
    main()
