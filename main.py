import os

TEXT = """Midnight Coffee Vanilla (inspired by Black Opium)
Makes 30 g (~17% strength). Weigh on a 0.1 g scale into a clean glass bottle:
1.0 g coffee CO2 extract (black coffee)
0.9 g vanillin crystals (vanilla)
0.9 g jasmine absolute, 10% in alcohol (white flowers)
0.7 g orange blossom absolute, 10% in alcohol (white flowers)
0.4 g pear accord (pear)
0.3 g pink pepper essential oil (pink pepper)
0.4 g patchouli essential oil (patchouli)
0.4 g cedarwood essential oil (cedar)
Fragrance total: 5.0 g. Add 25.0 g perfumer's alcohol (or 190-proof ethanol); total 30.0 g.
Cap and shake well; rest overnight and shake again if vanillin crystals remain. Macerate in a dark cupboard for 2-4 weeks, shaking daily for the first week. Let sediment settle, then decant/filter into a spray bottle if cloudy.
Patch test: dab a drop inside your elbow, wait 24 hours; do not use if it itches or reddens. Flammable: keep from flame, eyes and children. Do not ingest.
"""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
