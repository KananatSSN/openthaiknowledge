"""ข้อ 1.1 — the 7 in 87,956 is 7000 and the 9 in 72,192 is 90: 6910 apart.

The answer is the difference. ``check`` reads the places from the strings."""

PARAMS = {'m': 87956, 'd1': 7, 'n': 72192, 'd2': 9}
ANSWER = 6910
VARIANTS = [{'d1': 9, 'd2': 1}, {'n': 72912}, {'m': 87596}]


def solve(m=87956, d1=7, n=72192, d2=9):
    val = lambda x, d: d * 10 ** (len(str(x)) - 1 - str(x).index(str(d)))
    return abs(val(m, d1) - val(n, d2))


def check(m=87956, d1=7, n=72192, d2=9):
    def val(x, d):
        p = 1
        while x:
            if x % 10 == d:
                v = d * p
            x //= 10
            p *= 10
        return v
    return abs(val(m, d1) - val(n, d2))
