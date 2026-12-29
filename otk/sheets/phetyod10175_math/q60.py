"""ข้อ 60 — The pairs share 80, 100 and 90; 400 = 600 − 270 + t gives t = 70 and 70/400 = 7/40.

``check`` tries each t and adds the seven regions."""
PARAMS = {'b': 200}
ANSWER = 7 / 40
VARIANTS = [{'b': 210}]


def solve(b=200):
    ab, bc, ca = 180 + b - 300, b + 220 - 320, 220 + 180 - 310
    return (400 - (180 + b + 220) + ab + bc + ca) / 400


def check(b=200):
    hits = []
    for t in range(181):
        ab, bc, ca = 180 + b - 300 - t, b + 220 - 320 - t, 90 - t
        single = (180 - ab - ca - t, b - ab - bc - t, 220 - bc - ca - t)
        if min(ab, bc, ca, *single) >= 0 and ab + bc + ca + t + sum(single) == 400:
            hits.append(t)
    assert len(hits) == 1
    return hits[0] / 400
