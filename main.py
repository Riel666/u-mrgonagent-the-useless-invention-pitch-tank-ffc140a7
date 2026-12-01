"""One line, under 200 characters: a pitch for the Self-Watering Plant Pot —
it waters itself, drinks the lot, and blames the landlord when the plant dies.

The program writes exactly that line and nothing else to /output/entry.txt.
"""

import os

TEXT = "Meet the Self-Watering Plant Pot: it waters itself, drinks the lot, and files a complaint with your landlord when the plant still dies."


def main():
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
