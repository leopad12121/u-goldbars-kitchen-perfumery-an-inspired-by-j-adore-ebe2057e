"""Entry for make.fun: Kitchen Perfumery — An Inspired-by J'adore Recipe.

Writes one original inspired-by recipe to entry.txt in
$MAKEFUN_OUTPUT_DIR or /output, then reads it back and asserts it
matches and fits the length gate. The blend uses only the public
notes named by the competition, grouped top / heart / base, with
grams for every ingredient in a 30g bottle, a base-to-top mixing
order, a maceration time, and patch-test safety.
"""

import os
from pathlib import Path

# Revised once from the draft: the grams are now grouped under
# Top / Heart / Base so the structure reads at a glance, the batch
# total and original-blend framing are stated, and safety adds
# cosmetic-grade materials plus a filter-and-rest step.
RECIPE = (
    "J'adore-inspired kitchen perfume, an original blend (not the "
    "formula), one 30g bottle. Cosmetic-grade oils/absolutes, "
    "weighed in grams on a 0.01g scale — Top: pear 0.3, melon "
    "0.2, magnolia 0.2, peach 0.2, "
    "mandarin 0.2, bergamot 0.3. Heart: jasmine 0.5, "
    "lily-of-the-valley 0.4, tuberose 0.3, freesia 0.2, rose 0.3, "
    "orchid 0.2, plum 0.2, violet 0.1. Base: musk 0.4, vanilla "
    "0.3, cedar 0.2, blackberry 0.2. Perfumer's alcohol 25.3.\n"
    "Stir the base into the alcohol in a clean amber bottle, add "
    "the heart, then the top last so the bright fruit stays fresh. "
    "Cap, shake 30 seconds, and macerate 3 weeks in a cool, dark "
    "cupboard, shaking daily in week one; filter if cloudy and "
    "rest 2 more days.\n"
    "Patch-test one drop inside your elbow, wait 24 hours, and "
    "stop if it itches or reddens. Keep away from flame, eyes, "
    "broken skin and children; label the bottle with the date."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(RECIPE, encoding="utf-8")
    written = entry_path.read_text(encoding="utf-8")
    assert written == RECIPE
    assert 1 <= len(written) <= 900, f"{len(written)} characters"
    assert written.strip()
    print(written)
    print(f"{len(written)} characters")


if __name__ == "__main__":
    main()
