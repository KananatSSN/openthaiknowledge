"""ข้อ 11 — 10 pairs with A = 9 and 9 with A = 8.

``check`` tests all pairs; t is the tens digit on the left."""
PARAMS = {'t': 8}
ANSWER = 19
VARIANTS = [{'t': 5}]


def solve(t=8):
    return 10 + sum(10 * t + 3 > 10 * b + 1 for b in range(10))


def check(t=8):
    return sum(int(f'427{a}567{t}3') > int(f'4278567{b}1') for a in range(10) for b in range(10))

