import os

TEXT = """The Citrus-Cap Mademoiselle: 40-drop weekend blend (10 mL)

Need: 10 mL glass spray, funnel, 8 mL perfumer's alcohol (or 190-proof vodka), oils below.

1. Base first, into the bottle: patchouli 3 drops, vetiver 2, vanilla 4, white musk 3. Swirl.
2. Heart: May rose 6, jasmine 4, lychee 4. Swirl; lychee bridges rose and citrus, sweet not soapy.
3. Top: Sicilian (sweet) orange 6, bergamot 6. Add alcohol, cap, shake gently 20 seconds.
4. Rest dark overnight (48h if you can), shaking daily. Then the citrus cap: 2 fresh orange drops, shake. Held back, they keep the opening bright.
5. Spray a wrist, wait 10 min. Too sharp: +2 vanilla. Too soft: +2 bergamot. One change at a time.

Patch-test; FCF bergamot in sun. Bright citrus, rose-lychee heart, patchouli-musk dry-down.
"""

def main():
    assert 1 <= len(TEXT) <= 800, len(TEXT)
    assert TEXT.strip()
    assert 3 + 2 + 4 + 3 + 6 + 4 + 4 + 6 + 6 + 2 == 40  # drops, citrus cap included
    for note in ("orange", "bergamot", "rose", "jasmine", "lychee",
                 "patchouli", "vetiver", "vanilla", "white musk"):
        assert note in TEXT.lower(), note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    print(TEXT, end="")

if __name__ == "__main__":
    main()
