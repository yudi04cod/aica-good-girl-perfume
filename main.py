#!/usr/bin/env python3
"""Aica Good Girl Perfume - kitchen perfumery make.fun entry."""
import os
from pathlib import Path

TEXT = """Good Girl-inspired perfume — 30.0 g batch (~18% fragrance oils)
Weigh on a 0.01 g scale into a clean glass bottle:
- Perfumer's alcohol: 24.6 g
- Vanilla oleoresin: 1.2 g
- Tonka bean absolute: 0.9 g
- Cacao absolute: 0.8 g
- Tuberose absolute: 0.7 g
- Jasmine sambac absolute: 0.7 g
- Coffee CO2 extract: 0.6 g
- Bitter almond oil (10% dilution): 0.5 g
Method: warm thick absolutes in jars in warm water until pourable, add all to the alcohol, cap, shake 1 minute, label with the date. Macerate cool and dark 3-4 weeks, shaking daily in week one, then leave alone. Filter through an unbleached coffee filter into a spray bottle; cure 1 week before wearing, as vanilla, cacao and tonka soften the coffee-almond opening and round out the white flowers.
Safety: patch-test a drop on the inner elbow, wait 24 hours, stop if it itches or reddens. Keep off broken skin, away from eyes, flames and children — alcohol is flammable, and tonka/almond are potent, so never increase their share."""


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, f"text must be 1..1000 chars, got {len(TEXT)}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)
    print(f"chars={len(TEXT)}")


if __name__ == "__main__":
    main()
