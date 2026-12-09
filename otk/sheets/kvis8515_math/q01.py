"""ข้อ I.1 — unit cubes on the 8-cell top view (rows from the top: columns 1–3, 3–4, 2–3, 2), stacks of 1–3, front view (column maxima)
(2, 3, 1, 2) and side view (row maxima) (3, 2, 1, 2), as the transcriber matched the views; the largest surface area of a consistent
solid is 52.

The answer is that area. Both enumerate the stack heights that match the views; ``solve`` scores each by 2·cells + Σ4h − 2Σ min over
touching stacks, ``check`` builds the cubes and counts exposed faces.
"""

from itertools import product

CELLS = ((1, 1), (1, 2), (1, 3), (2, 3), (2, 4), (3, 2), (3, 3), (4, 2))
PARAMS = {"front": (2, 3, 1, 2), "side": (3, 2, 1, 2)}
ANSWER = 52
VARIANTS = [{"front": (1, 1, 1, 1), "side": (1, 1, 1, 1)}, {"front": (3, 3, 3, 3), "side": (3, 3, 3, 3)}, {"front": (2, 2, 1, 2), "side": (2, 2, 1, 2)}]
NOTE = ("A recollected item with hand-drawn views; the views are matched to the top view as the transcriber found consistent "
        "(front read from the other side, side rows reversed).")


def _fits(h, front, side):
    cols = {c: max(v for (r, cc), v in zip(CELLS, h) if cc == c) for c in range(1, 5)}
    rows = {r: max(v for (rr, c), v in zip(CELLS, h) if rr == r) for r in range(1, 5)}
    return tuple(cols[c] for c in range(1, 5)) == tuple(front) and tuple(rows[r] for r in range(1, 5)) == tuple(side)


def solve(front=(2, 3, 1, 2), side=(3, 2, 1, 2)):
    best = None
    for h in product(range(1, 4), repeat=len(CELLS)):
        if not _fits(h, front, side):
            continue
        H = dict(zip(CELLS, h))
        touch = sum(min(H[(r, c)], H[n]) for (r, c) in CELLS for n in ((r, c + 1), (r + 1, c)) if n in H)
        area = 2 * len(CELLS) + 4 * sum(h) - 2 * touch
        best = area if best is None else max(best, area)
    return best


def check(front=(2, 3, 1, 2), side=(3, 2, 1, 2)):
    best = None
    for h in product(range(1, 4), repeat=len(CELLS)):
        if not _fits(h, front, side):
            continue
        cubes = {(r, c, z) for (r, c), v in zip(CELLS, h) for z in range(v)}
        steps = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))
        area = sum(1 for (r, c, z) in cubes for d in steps if (r + d[0], c + d[1], z + d[2]) not in cubes)
        best = area if best is None else max(best, area)
    return best
