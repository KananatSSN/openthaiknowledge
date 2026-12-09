"""ข้อ 28 — 5 red, 6 blue, 5 orange, 2 white: (1) white as likely as the others? no; (2) orange and red equally likely: yes, 5/18 each; (3)
blue every time? no; (4) all colours equally likely? no: option 2.

The answer is the true option. ``check`` compares the colours' probabilities in exact fractions.
"""

from fractions import Fraction

PARAMS = {"balls": (("red", 5), ("blue", 6), ("orange", 5), ("white", 2))}
ANSWER = 2
VARIANTS = [{"balls": (("red", 5), ("blue", 5), ("orange", 5), ("white", 5))},
            {"balls": (("red", 4), ("blue", 6), ("orange", 5), ("white", 2))},
            {"balls": (("red", 0), ("blue", 6), ("orange", 0), ("white", 0))}]


def solve(balls=(("red", 5), ("blue", 6), ("orange", 5), ("white", 2))):
    c = dict(balls)
    others = [v for k, v in c.items() if k != "white"]
    true = {1: all(c["white"] == v for v in others), 2: c["orange"] == c["red"], 3: c["blue"] == sum(c.values()),
            4: len(set(c.values())) == 1}
    hits = [k for k, v in true.items() if v]
    return hits[0] if len(hits) == 1 else (hits if hits else None)


def check(balls=(("red", 5), ("blue", 6), ("orange", 5), ("white", 2))):
    n = sum(v for _, v in balls)
    p = {k: Fraction(v, n) for k, v in balls}
    true = {1: all(p["white"] == p[k] for k in p if k != "white"), 2: p["orange"] == p["red"], 3: p["blue"] == 1,
            4: len(set(p.values())) == 1}
    hits = [k for k, v in true.items() if v]
    return hits[0] if len(hits) == 1 else (hits if hits else None)
