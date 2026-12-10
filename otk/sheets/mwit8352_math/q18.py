"""ข้อ 18 — four teams, round robin, 2/1/0 points; A–B is the only draw, all four totals differ and D has the least: C (the team not
mentioned) has 4 points in every such table.

The answer is C's points. ``solve`` runs over all 3⁶ results and keeps those with exactly one draw, A–B; ``check`` fixes that draw and
runs over the 2⁵ winners of the other matches.
"""

from itertools import product

PARAMS = {"draw": ("A", "B"), "last": "D"}
ANSWER = 4
VARIANTS = [{"last": "C"}, {"draw": ("A", "C"), "last": "D"}, {"draw": ("C", "D"), "last": "A"}]
TEAMS = "ABCD"
MATCHES = [(a, b) for i, a in enumerate(TEAMS) for b in TEAMS[i + 1:]]


def _answer(tables, draw, last):
    other = [t for t in TEAMS if t not in draw and t != last]
    vals = {tab[other[0]] for tab in tables}
    return vals.pop() if len(vals) == 1 else None


def _valid(pts, last):
    return len(set(pts.values())) == 4 and min(pts, key=pts.get) == last


def solve(draw=("A", "B"), last="D"):
    tables = []
    for res in product((0, 1, 2), repeat=6):
        if [m for m, r in zip(MATCHES, res) if r == 1] != [tuple(sorted(draw))]:
            continue
        pts = dict.fromkeys(TEAMS, 0)
        for (a, b), r in zip(MATCHES, res):
            pts[a] += r
            pts[b] += 2 - r
        if _valid(pts, last):
            tables.append(pts)
    return _answer(tables, draw, last)


def check(draw=("A", "B"), last="D"):
    rest = [m for m in MATCHES if set(m) != set(draw)]
    tables = []
    for winners in product((0, 1), repeat=len(rest)):
        pts = dict.fromkeys(TEAMS, 0)
        pts[draw[0]] += 1
        pts[draw[1]] += 1
        for m, w in zip(rest, winners):
            pts[m[w]] += 2
        if _valid(pts, last):
            tables.append(pts)
    return _answer(tables, draw, last)
