"""ข้อ 5 — a = d·10^k + b = 29b means d·10^k = 28b; with k = 2, b = 25d/7 needs d = 7: b = 25 and a = 725.

The answer is the least a for the multiple m. ``check`` tries every a."""

PARAMS = {'m': 29}
ANSWER = 725
VARIANTS = [{'m': 21}, {'m': 26}, {'m': 31}]


def solve(m=29):
    k = 1
    while True:
        for d in range(1, 10):
            if d * 10 ** k % (m - 1) == 0:
                b = d * 10 ** k // (m - 1)
                if 0 < b < 10 ** k:
                    return d * 10 ** k + b
        k += 1


def check(m=29):
    for a in range(10, 10 ** 7):
        s = str(a)
        b = int(s[1:])
        if b > 0 and a == m * b:
            return a
    return None
