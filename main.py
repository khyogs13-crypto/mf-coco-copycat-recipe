from pathlib import Path

TEXT = """Musk-Sandwich Citrus Rose (original inspired-by blend, not the official formula)
Makes 30 ml, about 15% fragrance. You need a 30 ml spray bottle, funnel, and dropper oils.
1) Pour 25.5 ml perfumer's alcohol (95% cosmetic ethanol) into the bottle.
2) Add the base first: 9 drops white musk, 8 patchouli, 4 vetiver, 8 vanilla.
3) Add the heart: 12 May rose, 10 jasmine, 6 lychee fragrance oil.
4) Add the top: 14 Sicilian orange and 10 bergamot.
5) Finish with 9 more drops white musk. This musk sandwich softens the patchouli while keeping the citrus bright.
6) Cap, shake 30 seconds, rest in a dark cupboard 24 hours, shake again, then spray once on a blotter or wrist.
Patch-test first; stop if irritated. Keep away from flames and eyes, and never wear the oils undiluted."""

def main() -> None:
    assert 1 <= len(TEXT) <= 800, len(TEXT)
    assert TEXT.strip()
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(TEXT, encoding="utf-8")
    except OSError:
        print(TEXT)

if __name__ == "__main__":
    main()
