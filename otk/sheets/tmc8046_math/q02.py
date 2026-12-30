"""ข้อ 2 — 25 in base 56 is 2 · 56 + 5 = 117 and 20 in base 13 is 26; 143 has the digit sum 8.

``check`` counts up in the two bases; b is the 56."""
PARAMS = {'b': 56}
ANSWER = 8
VARIANTS = [{'b': 16}]


def solve(b=56):
    return sum(map(int, str(2 * b + 5 + 2 * 13)))


def check(b=56):
    def count(tens, ones, base):
        n = t = u = 0
        while (t, u) != (tens, ones):
            n, u = n + 1, u + 1
            if u == base:
                t, u = t + 1, 0
        return n
    n, s = count(2, 5, b) + count(2, 0, 13), 0
    while n:
        n, d = divmod(n, 10)
        s += d
    return s

