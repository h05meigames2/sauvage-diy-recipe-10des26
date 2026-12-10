"""Sauvage at Home: One DIY Recipe — make.fun entry.

Writes a single short DIY recipe that recreates the Dior Sauvage scent
at home from its public notes (Calabrian bergamot top; Sichuan pepper,
lavender and star anise heart; ambroxan and vanilla base), with measured
proportions, mixing order, maceration and dilution steps, and safety
notes, to /output/entry.txt. Deterministic: the same text every run.
"""

import os

RECIPE = """DIY Sauvage-Inspired EDP — 50 mL, 20% concentrate
TOP: Calabrian bergamot 8% (4.0 mL). HEART: lavender 4% (2.0 mL), Sichuan pepper 1.5% (0.75 mL), star anise 0.7% (0.35 mL). BASE: ambroxan 3% (1.5 g), vanilla absolute 2.8% (1.4 mL). Dilute to 50 mL with 96% perfumer's alcohol (40 mL = 80% of formula).
1. Dissolve ambroxan in the alcohol in a dark glass bottle.
2. Add vanilla, then lavender, pepper and anise, bergamot last; stir 1 min.
3. Macerate sealed, dark and cool for 4 weeks; shake twice a week.
4. Chill 24 h, filter through a coffee filter, bottle; rest 48 h, shake before use.
SAFETY: patch-test 24 h on inner forearm before skin use; alcohol is flammable — no open flame, ventilate well; store dark, cool, away from children."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(RECIPE) <= 1000 or not RECIPE.strip():
        raise ValueError("recipe must be 1-1000 non-blank characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(OUTPUT_PATH, 0o644)
    print(RECIPE)


if __name__ == "__main__":
    main()
