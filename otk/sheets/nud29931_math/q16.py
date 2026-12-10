"""ข้อ 16 — a 10 × 15 × 8 m pool with 525 m³ of water: depth 3.5 m, so the surface is 4.5 m below the rim (option 4).

The answer is the gap. ``check`` fills the pool in 1 cm layers.
"""

PARAMS = {"w": 10, "l": 15, "d": 8, "V": 525}
ANSWER = 4.5
VARIANTS = [{"V": 600}, {"d": 10}, {"w": 5, "V": 300}]
TOL = 1e-9


def solve(w=10, l=15, d=8, V=525):  # noqa: E741
    return d - V / (w * l)


def check(w=10, l=15, d=8, V=525):  # noqa: E741
    cm, vol = 0, 0
    while vol < V * 100 - 1e-9:
        vol += w * l
        cm += 1
    return d - cm / 100
