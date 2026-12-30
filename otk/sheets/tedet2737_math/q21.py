"""ข้อ 21 — 6(L + W) = 42.

``check`` finds the length and the width; p is the first perimeter."""
PARAMS = {'p': 46}
ANSWER = 28
VARIANTS = [{'p': 52}]


def solve(p=46):
    return (p + 38) // 6 * 2


def check(p=46):
    for a in range(1, 100):          # half centimetres
        for b in range(1, 100):
            if 4 * a + 2 * b == p and 2 * a + 4 * b == 38:
                return 2 * a + 2 * b

