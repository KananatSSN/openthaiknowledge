"""ข้อ 36 — box plots read off the figure (min, Q1, median, Q3, max): 6/4 reaches 100, so someone scored full marks; in 6/2 Q3 = 82, so only
about a quarter scored above 80; in 6/3 Q1 = 52 > 50, so at most 25% scored below 50 (true); 6/3's range 36 is not the largest (6/4: 40).
Option 3.

The answer is the true option. ``solve`` reads the quartiles; ``check`` builds a class of 41 scores per plot and counts.
"""

PARAMS = {"boxes": {"6/1": (54, 71, 75, 79, 86), "6/2": (50, 64, 75, 82, 87), "6/3": (40, 52, 60, 68, 76), "6/4": (60, 74.5, 84, 92, 100)}}
ANSWER = 3
VARIANTS = [{"boxes": {"6/1": (54, 71, 75, 79, 86), "6/2": (50, 64, 81, 82, 87), "6/3": (40, 52, 60, 68, 76), "6/4": (60, 74.5, 84, 92, 99)}},
            {"boxes": {"6/1": (54, 71, 75, 79, 86), "6/2": (50, 64, 75, 82, 87), "6/3": (30, 48, 60, 68, 76), "6/4": (60, 74.5, 84, 92, 100)}},
            {"boxes": {"6/1": (54, 71, 75, 79, 86), "6/2": (50, 64, 75, 82, 87), "6/3": (40, 52, 60, 68, 98), "6/4": (60, 74.5, 84, 92, 95)}}]


def _pick(c):
    hits = [k for k, v in c.items() if v]
    return hits[0] if len(hits) == 1 else (tuple(hits) if hits else None)


def solve(boxes={"6/1": (54, 71, 75, 79, 86), "6/2": (50, 64, 75, 82, 87), "6/3": (40, 52, 60, 68, 76), "6/4": (60, 74.5, 84, 92, 100)}):
    rng = {k: v[4] - v[0] for k, v in boxes.items()}
    return _pick({1: all(v[4] < 100 for v in boxes.values()), 2: boxes["6/2"][2] > 80, 3: boxes["6/3"][1] >= 50,
                  4: max(rng, key=rng.get) == "6/3" and list(rng.values()).count(rng["6/3"]) == 1})


def check(boxes={"6/1": (54, 71, 75, 79, 86), "6/2": (50, 64, 75, 82, 87), "6/3": (40, 52, 60, 68, 76), "6/4": (60, 74.5, 84, 92, 100)}):
    cls = {}
    for k, (lo, q1, md, q3, hi) in boxes.items():
        s = []
        for a, b in ((lo, q1), (q1, md), (md, q3), (q3, hi)):
            s += [a + (b - a) * i / 10 for i in range(10)]
        cls[k] = sorted(s + [hi])
    rng = {k: max(v) - min(v) for k, v in cls.items()}
    c2 = cls["6/2"]
    c3 = cls["6/3"]
    return _pick({1: not any(x >= 100 for v in cls.values() for x in v), 2: sum(x > 80 for x in c2) > len(c2) / 2,
                  3: sum(x < 50 for x in c3) <= len(c3) / 4, 4: all(rng["6/3"] > r for k, r in rng.items() if k != "6/3")})
