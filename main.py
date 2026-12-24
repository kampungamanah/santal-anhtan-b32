#!/usr/bin/env python3
"""Kitchen perfumery: an original Santal-33-inspired formula.

Nine candidate variants are scored in-program on balance (sandalwood-led,
creamy/smoky/leathery, nothing swamping), realism (weighable amounts that
sum to a round batch), safety (potent materials kept as traces) and clarity
(few enough lines to follow). The winner is written to /output/entry.txt,
falling back to ./output/entry.txt when /output is not writable locally.
"""

# Each variant: grams in a 10.00 g concentrate batch.
# Keys: cardamom, violet leaf 10%, orris 10%, cypriol (papyrus facet),
# Australian sandalwood, Virginia cedar, birch tar 10% (leather),
# labdanum/benzoin amber accord, ambroxan, Iso E Super.
VARIANTS = [
    ("balanced",   [0.35, 0.10, 0.60, 0.45, 3.80, 2.20, 0.25, 1.15, 0.60, 0.50]),
    ("smoke-heavy",[0.35, 0.10, 0.40, 0.80, 3.40, 2.20, 0.70, 1.15, 0.40, 0.50]),
    ("powdery",    [0.25, 0.20, 1.40, 0.30, 3.40, 1.80, 0.15, 1.10, 0.60, 0.80]),
    ("cedar-dry",  [0.30, 0.10, 0.40, 0.40, 2.60, 3.90, 0.25, 0.95, 0.60, 0.50]),
    ("amber-sweet",[0.30, 0.10, 0.50, 0.30, 3.20, 1.70, 0.15, 2.65, 0.60, 0.50]),
    ("green-top",  [0.80, 0.45, 0.50, 0.40, 3.50, 2.00, 0.20, 1.05, 0.60, 0.50]),
    ("thin",       [0.35, 0.10, 0.60, 0.45, 3.80, 2.20, 0.25, 1.15, 0.10, 1.00]),
    ("leather-forward", [0.35, 0.10, 0.50, 0.55, 3.50, 2.00, 0.85, 1.05, 0.60, 0.50]),
    ("soft-cream", [0.30, 0.10, 0.80, 0.35, 4.20, 1.70, 0.15, 1.20, 0.70, 0.50]),
]
NAMES = ["cardamom", "violet", "orris", "cypriol", "sandalwood",
         "cedar", "birch", "amber", "ambroxan", "iso_e"]
# Target shares (%) for a warm sandalwood-led profile.
TARGET = [3.5, 1.0, 6.0, 4.5, 38.0, 22.0, 2.5, 11.5, 6.0, 5.0]


def score(amounts):
    total = sum(amounts)
    shares = [a / total * 100 for a in amounts]
    # Balance: closeness to target, sandalwood must lead, cedar second.
    balance = 100 - sum(abs(s - t) for s, t in zip(shares, TARGET))
    if shares[4] < 30 or shares[4] < shares[5]:
        balance -= 25
    # Realism: round 10 g total, every amount weighable on a 0.01 g scale.
    realism = 100 - abs(total - 10.0) * 40
    realism -= sum(15 for a in amounts if a < 0.10)
    # Safety: potent traces (violet leaf, birch tar) stay small.
    safety = 100 - max(0.0, amounts[1] - 0.15) * 120 \
                 - max(0.0, amounts[6] - 0.30) * 90
    # Clarity: ten lines is followable; penalise extremes that need caveats.
    clarity = 100 - sum(6 for s in shares if s > 45 or s < 0.8)
    return balance * 0.45 + realism * 0.25 + safety * 0.20 + clarity * 0.10


def render(a):
    text = (
        "Santal-33-inspired EDP (original)\n"
        "Concentrate 10.00g total (0.01g scale):\n"
        f"Top: cardamom EO {a[0]:.2f}g; violet leaf abs. 10% {a[1]:.2f}g\n"
        f"Heart: orris butter 10% (iris) {a[2]:.2f}g; cypriol (papyrus facet) {a[3]:.2f}g\n"
        f"Base: Australian sandalwood EO {a[4]:.2f}g; Virginia cedar EO {a[5]:.2f}g; "
        f"birch tar 10% (leather) {a[6]:.2f}g; labdanum+benzoin (amber) {a[7]:.2f}g; "
        f"ambroxan {a[8]:.2f}g; Iso E Super {a[9]:.2f}g\n"
        "Mix base>heart>top in glass; pre-dissolve ambroxan in alcohol. "
        "Rest 7d dark, labelled+dated. Dilute 4.00g + 16.00g perfumer's alcohol "
        "= 20.00g at 20%. Macerate/cure 4-6 wks cool+dark, shake daily wk1, "
        "then weekly; blotter-test weekly, coffee-filter if cloudy.\n"
        "Fixes: too smoky/leathery: halve birch tar; too powdery: cut orris 0.20g, "
        "add sandalwood; flat opening: +0.05g cardamom; harsh alcohol: cure longer "
        "or dilute to 15%; too dry: +0.20g amber, -0.20g cedar.\n"
        "Safety: check supplier SDS/IFRA max first; never apply concentrate. "
        "Patch-test diluted spray on inner elbow 24-48h; stop if red/itchy. "
        "Keep from eyes, broken skin, flames, children."
    )
    return text


def main():
    ranked = sorted(VARIANTS, key=lambda v: score(v[1]), reverse=True)
    for name, amounts in ranked:
        print(f"{name:16s} score={score(amounts):6.2f} total={sum(amounts):.2f}g")
    best_name, best = ranked[0]
    entry = render(best)
    assert 1 <= len(entry) <= 1000, f"entry is {len(entry)} chars"
    assert abs(sum(best) - 10.0) < 1e-9
    print(f"winner={best_name} chars={len(entry)}")
    print(entry)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(entry)
    except OSError:
        import os
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(entry)


if __name__ == "__main__":
    main()
