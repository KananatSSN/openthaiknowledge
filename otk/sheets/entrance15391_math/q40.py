"""ข้อ 40 — Of 60 pupils the 45th mark is 70.5 and the 54th is 80.5: 10 marks of 100.

``check`` finds both marks by bisection on the cumulative count."""
PARAMS = {'decile': 9}
ANSWER = 10
VARIANTS = [{'decile': 8}]
_F = (2, 5, 8, 24, 6, 9, 6)


def solve(decile=9):
    def mark(rank):
        below = 0
        for i, f in enumerate(_F):
            if below + f >= rank:
                return 20.5 + 10 * i + 10 * (rank - below) / f
            below += f
    return mark(60 * decile / 10) - mark(45)


def check(decile=9):
    def count(x):
        return sum(f * min(1, max(0, (x - 20.5 - 10 * i) / 10)) for i, f in enumerate(_F))

    def mark(rank):
        lo, hi = 20.5, 90.5
        for _ in range(80):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if count(m) < rank else (lo, m)
        return lo
    return mark(6 * decile) - mark(45)
