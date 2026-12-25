"""ข้อ 48 — f(7) = 145 and f(16) = 766 (f(x) = 3x² − 2): 911.

``ask`` are the 7 and 16. ``check`` uses the three properties."""
PARAMS = {'ask': (7, 16)}
ANSWER = 911
VARIANTS = [{'ask': (3, 8)}, {'ask': (5, 2)}, {'ask': (9, 10)}]


def solve(ask):
    return sum(3 * n * n - 2 for n in ask)


def check(ask):
    def f(n):
        if n == 1:
            return 1
        return 4 * f(n // 2) + 6 if n % 2 == 0 else f(n - 2) + 12 * (n - 2) + 12
    return sum(map(f, ask))
