"""ข้อ 10 — 6767 + 777 = 7544.

``check`` works column by column with the carries; h is the 5 in the sum."""
from itertools import permutations

PARAMS = {'h': 5}
ANSWER = 674
VARIANTS = [{'h': 3}]


def solve(h=5):
    found = [(a, b, c) for a, b, c in permutations(range(10), 3) if a and b and 1010 * a + 101 * b + 111 * b == 1000 * b + 100 * h + 11 * c]
    return 100 * found[0][0] + 10 * found[0][1] + found[0][2] if len(found) == 1 else None


def check(h=5):
    fit = set()
    for b in range(1, 10):
        one, c = divmod(b + b, 10)
        for a in range(1, 10):
            two, d = divmod(a + b + one, 10)
            three, e = divmod(b + b + two, 10)
            if d == c and e == h and a + three == b and len({a, b, c}) == 3:
                fit.add(int(f'{a}{b}{c}'))
    return fit.pop() if len(fit) == 1 else None

