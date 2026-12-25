"""ข้อ 18 — b(a + 1) = 1 gives (0, 1) or (−2, −1); only the second has f(f(f(1))) = −11. Then f⁴(x) = 16x + 5: 29,580.

``n`` is the 60. ``check`` tries a and b and applies f four times."""
PARAMS = {'n': 60}
ANSWER = 29580
VARIANTS = [{'n': 1}, {'n': 5}, {'n': 100}]


def solve(n):
    return 16 * n * (n + 1) // 2 + 5 * n


def check(n):
    def times(a, b, x, k):
        for _ in range(k):
            x = a * x + b
        return x
    out = {sum(times(a, b, x, 4) for x in range(1, n + 1)) for a in range(-30, 31) for b in range(-30, 31)
           if times(a, b, 0, 2) == 1 and times(a, b, 1, 3) == -11}
    return out.pop() if len(out) == 1 else None
