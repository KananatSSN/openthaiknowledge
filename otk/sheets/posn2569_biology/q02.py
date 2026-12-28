"""Q2: membranes of bacteria at 70 °C (A) and -2 °C (B). A needs fatty acids with a high melting
point, 1 or 2; B needs a low one, 4 or 5 (ง). Each double bond bends the tail and lowers it."""

MELTING = {0: 70, 1: 16, 2: -5, 3: -11}  # the paper's 18-carbon rows, by number of double bonds
BENDS = {"no_double": 0, "one_double": 1, "two_double": 2, "three_double": 3}


def solve(case="cold", parts=("no_double", "one_double", "two_double", "three_double")):
    bends = [BENDS[part] for part in parts]
    wanted = {"hot": min(bends), "cold": max(bends)}.get(case)
    if wanted is None:
        wanted = next(b for b, t in MELTING.items() if t == case)
    return "ABCD"[bends.index(wanted)]


def check(case="cold", parts=("no_double", "one_double", "two_double", "three_double")):
    """Rank the panels by melting point: the hot spring needs the highest, the ice the lowest."""
    ranked = sorted("ABCD", key=lambda m: MELTING[BENDS[parts["ABCD".index(m)]]])
    if case in ("hot", "cold"):
        return ranked[-1 if case == "hot" else 0]
    return ranked[sorted(MELTING.values()).index(case)]


PARAMS = {"case": "cold", "parts": ("no_double", "one_double", "two_double", "three_double")}
VARIANTS = [{"case": c, "parts": ("two_double", "no_double", "three_double", "one_double")}
            for c in ("hot", 16, -5)]
ANSWER = solve(**PARAMS)
