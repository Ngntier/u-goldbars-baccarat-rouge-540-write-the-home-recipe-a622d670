"""Writes an original inspired-by home fragrance recipe."""

import os
from pathlib import Path

RECIPE = (
    "Amber Sugar, at Home (an original inspired-by blend, 10 ml)\n\n"
    "From a perfumery supplier, get 10% dilutions in perfumer's alcohol of: "
    "ambroxan, ethyl maltol (the spun-sugar note), saffron tincture, jasmine "
    "absolute, cedarwood, fir balsam, oakmoss absolute, and a woody-amber "
    "accord for the amberwood/ambergris heart.\n\n"
    "In a clean glass vial combine, in this order: ambroxan 0.6 ml, ethyl "
    "maltol 0.4 ml, woody-amber accord 0.15 ml, saffron 0.2 ml, jasmine "
    "0.2 ml, cedarwood 0.2 ml, fir balsam 0.15 ml, oakmoss 0.1 ml — 2.0 ml "
    "of concentrate. Top up with 8.0 ml perfumer's alcohol (a wearable "
    "20% strength), cap, and shake gently.\n\n"
    "Macerate two weeks in a dark cupboard, shaking once a day the first "
    "week; the saffron sparkle settles into the amber as it rests. Patch-"
    "test first, then wear one or two sprays on pulse points — it blooms "
    "loud, so less is more. Store cool, dark, and upright; judge it after "
    "the full rest, not on day one."
)


# Proportions sum to 2.0 ml concentrate in 10 ml total.
def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
