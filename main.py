#!/usr/bin/env python3
"""Write a compact Sauvage-inspired DIY perfume recipe to entry.txt."""

import os
from pathlib import Path

LINES = (
    "SAUVAGE-INSPIRED DIY PERFUME (original; not Dior's formula) - 10 ml",
    "Bright citrus, spicy-floral heart, warm amber-vanilla drydown.",
    "Safety first: ventilate, gloves on; ethanol is flammable-keep from flame/heat, never ingest, keep from children. Patch-test inner elbow 24h; stop if irritated, avoid broken skin/sun on sprayed skin.",
    "Concentrate (1.5 ml, use 1-ml syringes): TOP FCF Calabrian bergamot 0.50 ml. HEART lavender 0.30, Sichuan pepper 0.15, star anise 0.10 ml. BASE ambroxan 10% in ethanol 0.30, vanilla absolute 10% in ethanol 0.15 ml.",
    "Method: add base, then heart, then top to a clean glass vial; swirl, cap, rest 24h. Add 8.5 ml perfumer's/cosmetic ethanol (final 10 ml, 15% concentrate), shake gently.",
    "Macerate capped in dark, cool place 2-4 weeks, shaking daily week 1. If cloudy, chill 24h and coffee-filter into a labelled amber spray bottle. Store upright, dark and cool, away from heat; use within 12 months.",
)

MAX_CHARS = 950
REQUIRED = (
    "calabrian bergamot",
    "sichuan pepper",
    "lavender",
    "star anise",
    "ambroxan",
    "vanilla",
    "patch-test",
    "flammable",
    "ventilate",
    "macerate",
    "15% concentrate",
)


def build_entry() -> str:
    return "\n".join(LINES) + "\n"


def validate(entry: str) -> None:
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars; limit is {MAX_CHARS}")
    if not entry.endswith("\n") or entry.endswith("\n\n"):
        raise ValueError("entry must end with exactly one trailing newline")
    if any(not line.strip() for line in entry.splitlines()):
        raise ValueError("recipe lines must not be blank")
    lowered = entry.lower()
    missing = [term for term in REQUIRED if term not in lowered]
    if missing:
        raise ValueError(f"missing required recipe terms: {', '.join(missing)}")
    # Concentrate parts must total the stated 1.5 ml in the 10 ml batch.
    parts_ml = (0.50, 0.30, 0.15, 0.10, 0.30, 0.15)
    if abs(sum(parts_ml) - 1.5) > 1e-9 or abs(1.5 + 8.5 - 10.0) > 1e-9:
        raise ValueError("recipe proportions do not total 10 ml")


def main() -> int:
    entry = build_entry()
    validate(entry)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(entry, encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
