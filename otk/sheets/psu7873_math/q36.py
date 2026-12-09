"""ข้อ 36 — divisible by 45 means ending in 5 with digit sum a multiple of 9; five digits (two 6s, three 5s) is the shortest, and
the least such number is 55665: N/90 = 618.5, nearest choice 618.

The answer is the nearest choice. ``solve`` builds numbers length by length; ``check`` steps through multiples of 45."""

PARAMS = {'digits': (5, 6), 'd': 45, 'opts': (513, 618, 702, 839, 945)}
ANSWER = 618
VARIANTS = [{'d': 15}, {'d': 9}, {'opts': (600, 610, 620, 630, 640)}]


def solve(digits=(5, 6), d=45, opts=(513, 618, 702, 839, 945)):
    from itertools import product
    for L in range(1, 20):
        for t in product(sorted(digits), repeat=L):
            n = int("".join(map(str, t)))
            if n % d == 0:
                v = n / 90
                return min(opts, key=lambda o: (abs(o - v), o))
    return None


def check(digits=(5, 6), d=45, opts=(513, 618, 702, 839, 945)):
    n = d
    while not set(str(n)) <= {str(x) for x in digits}:
        n += d
    v = n / 90
    return min(opts, key=lambda o: (abs(o - v), o))
