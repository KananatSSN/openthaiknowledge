"""ข้อ 13 — the figure's segments on a 4 × 2 rectangle (A, B, C on top, F, E, D below, G the midpoint of BE, H where BD and CE cross):
the shortest way from A to D is A-G-H-D, √5 + 1 + √2, which with the given roundings is 2.23 + 1 + 1.41 = 4.64.

The answer is the path length with the paper's roundings. ``solve`` runs Dijkstra on exact lengths; ``check`` tries every simple path.
"""

import math
from itertools import permutations

PARAMS = {"w": 2, "h": 2, "roots": ((2, 1.41), (3, 1.73), (5, 2.23))}
ANSWER = 4.64
VARIANTS = [{"roots": ((2, 1.414), (3, 1.732), (5, 2.236))}, {"roots": ((2, 1.4), (3, 1.7), (5, 2.2))}, {"roots": ((2, 1.42), (3, 1.73), (5, 2.24))}]
TOL = 1e-9


def _graph(w, h):
    P = {"A": (0, h), "B": (w, h), "C": (2 * w, h), "F": (0, 0), "E": (w, 0), "D": (2 * w, 0), "G": (w, h / 2), "H": (1.5 * w, h / 2)}
    E = ["AB", "BC", "CD", "DE", "EF", "FA", "BG", "GE", "AE", "AG", "GH", "BH", "HD", "CH", "HE"]
    return P, E


def _sq(P, e):
    (x1, y1), (x2, y2) = P[e[0]], P[e[1]]
    return (x1 - x2) ** 2 + (y1 - y2) ** 2


def _rounded(sq, roots):
    table = dict(roots)
    r = math.isqrt(int(sq))
    if r * r == sq:
        return float(r)
    for k, v in table.items():
        m = math.isqrt(int(sq // k))
        if m * m * k == sq:
            return m * v
    return math.sqrt(sq)


def solve(w=2, h=2, roots=((2, 1.41), (3, 1.73), (5, 2.23))):
    P, E = _graph(w, h)
    adj = {}
    for e in E:
        adj.setdefault(e[0], []).append((e[1], e))
        adj.setdefault(e[1], []).append((e[0], e))
    best, prev, done = {"A": 0.0}, {}, set()
    while True:
        u = min((v for v in best if v not in done), key=best.get)
        if u == "D":
            break
        done.add(u)
        for v, e in adj[u]:
            d = best[u] + math.sqrt(_sq(P, e))
            if d < best.get(v, math.inf):
                best[v], prev[v] = d, e
    total, v = 0.0, "D"
    while v != "A":
        e = prev[v]
        total += _rounded(_sq(P, e), roots)
        v = e[0] if e[1] == v else e[1]
    return round(total, 6)


def check(w=2, h=2, roots=((2, 1.41), (3, 1.73), (5, 2.23))):
    P, E = _graph(w, h)
    es = {frozenset(e): e for e in E}
    inner = [k for k in P if k not in "AD"]
    best = None
    for n in range(len(inner) + 1):
        for mid in permutations(inner, n):
            path = ("A",) + mid + ("D",)
            steps = [es.get(frozenset(p)) for p in zip(path, path[1:])]
            if all(steps):
                exact = sum(math.sqrt(_sq(P, e)) for e in steps)
                if best is None or exact < best[0] - 1e-12:
                    best = (exact, steps)
    return round(sum(_rounded(_sq(P, e), roots) for e in best[1]), 6)
