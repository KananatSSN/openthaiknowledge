"""ข้อ 5 — ABP and CDP together are half of the square, so the square is 98 and its perimeter 4 · 7√2 = 28√2.

``check`` finds P inside the square; areas are the three areas and the answer is the square of the perimeter."""
PARAMS = {'areas': (20, 21, 29)}
ANSWER = 1568
TOL = 1e-6
VARIANTS = [{'areas': (10, 12, 40)}]


def solve(areas=(20, 21, 29)):
    return 16 * 2 * (areas[0] + areas[2])


def check(areas=(20, 21, 29)):
    lo, hi = 0.0, 1000.0
    for _ in range(200):
        side = (lo + hi) / 2
        # P is 2·ABP/side above AB and 2·CDP/side below CD
        lo, hi = (side, hi) if 2 * areas[0] / side + 2 * areas[2] / side > side else (lo, side)
    assert 2 * areas[1] / lo < lo
    return (4 * lo) ** 2

