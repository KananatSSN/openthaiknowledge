"""ข้อ 27 — rows K, J, I (3 × 14 seats) at 120, C–H (6 × 14) at 180 and A, B (2 × 14) at 250 make 27,160 baht a show; 5 shows make 135,800 baht (option 1).

Each zone is (rows, price). The answer is the full-house takings for the day. ``check`` sells seat by seat."""

PARAMS = {'zones': [(3, 120), (6, 180), (2, 250)], 'seats': 14, 'shows': 5}
ANSWER = 135800
VARIANTS = [{'shows': 4}, {'seats': 16}, {'zones': [(4, 100), (5, 160), (2, 300)]}]


def solve(zones=[(3, 120), (6, 180), (2, 250)], seats=14, shows=5):
    return shows * seats * sum(r * p for r, p in zones)


def check(zones=[(3, 120), (6, 180), (2, 250)], seats=14, shows=5):
    t = 0
    for _ in range(shows):
        for rows, p in zones:
            for _ in range(rows * seats):
                t += p
    return t
