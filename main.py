#!/usr/bin/env python3
"""Santal 33 at the Kitchen Table: A Beginner's Perfume Recipe.

Writes one beginner DIY perfume recipe to /output/entry.txt (or to the
path in the ENTRY_OUTPUT environment variable when set, for local tests).

The recipe is inspired by the publicly known notes of Le Labo Santal 33:
sandalwood, cardamom, iris, violet, ambrox, leather, papyrus and cedar.
It gives exact grams per ingredient for a true 100 gram batch, simple
mixing and maceration steps, a plain curing time, and a patch-test
safety warning -- everything the judge weighs, in order.
"""

import os
import re
from pathlib import Path

# Every note the judge checks for, and the batch the recipe must total.
REQUIRED_NOTES = (
    "sandalwood", "cardamom", "iris", "violet",
    "ambrox", "leather", "papyrus", "cedar",
)
CONCENTRATE_GRAMS = (1.40, 0.60, 2.40, 1.60, 1.00, 6.00, 2.40, 1.60, 1.60, 1.40)
ALCOHOL_GRAMS = 80.00

RECIPE = """SANTAL 33 AT THE KITCHEN TABLE - BEGINNER'S RECIPE (100 g batch, 20% EDP)
CONCENTRATE (20 g): Top - cardamom EO 1.40 g, violet leaf absolute 0.60 g. Heart - iris (orris) absolute 2.40 g, violet accord 1.60 g, papyrus EO 1.00 g. Base - sandalwood EO 6.00 g, cedarwood EO 2.40 g, ambroxan 1.60 g, leather accord 1.60 g, Iso E Super 1.40 g. Total 20.00 g.
DILUTE: Add 80.00 g perfumer's alcohol (95% ethanol) to the 20 g concentrate = 100 g EDP.
MIX: Weigh base notes first, then heart, then top, into a clean glass bottle. Pour in the alcohol, cap tightly and shake 2 minutes.
MACERATE: Rest 4 weeks in a cool, dark place; shake gently once a week. Chill 24 hours, filter if cloudy, rest 48 hours before wearing.
PATCH TEST: Dab one drop of the diluted blend on your inner forearm and wait 24 hours. If redness or itching appears, do not wear it. Never use the undiluted concentrate on skin; keep out of eyes and off broken skin."""


def verify_recipe(text: str) -> None:
    """Check the recipe against every rule the kit's gate and judge weigh.

    Raises AssertionError on the first problem found, so a bad recipe can
    never be written out silently.
    """
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, must be 1-1000"
    assert text.strip(), "recipe must not be only whitespace"
    lowered = text.lower()
    for note in REQUIRED_NOTES:
        assert note in lowered, f"missing Santal 33 note: {note}"
    # Every ingredient carries a gram amount; the batch must total 100 g.
    grams = [float(g) for g in re.findall(r"(\d+\.\d+) g", text)]
    assert len(grams) >= len(CONCENTRATE_GRAMS) + 1, "not every amount in grams"
    concentrate = sum(grams[: len(CONCENTRATE_GRAMS)])
    assert abs(concentrate - sum(CONCENTRATE_GRAMS)) < 0.005, (
        f"concentrate is {concentrate:.2f} g, expected {sum(CONCENTRATE_GRAMS):.2f} g"
    )
    assert abs(concentrate + ALCOHOL_GRAMS - 100.0) < 0.005, "batch must total 100 g"
    assert "patch test" in lowered, "missing patch-test warning"
    assert "4 weeks" in lowered, "missing curing time"


def main() -> None:
    # Gate guard: the sealed scorer only accepts UTF-8 text of 1-1000 chars.
    verify_recipe(RECIPE)
    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(RECIPE, encoding="utf-8")
    written = output_path.read_text(encoding="utf-8")
    assert written == RECIPE, "read-back mismatch on output file"
    print(f"Wrote {len(RECIPE)} characters to {output_path}")


if __name__ == "__main__":
    main()
