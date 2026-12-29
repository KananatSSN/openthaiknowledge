"""ข้อ 37 — Σ n(3n − 1)/2 · x^(n − 1) = (1 + 2x)/(1 − x)³, which is 45/8 at x = 1/3.

``check`` adds terms, and tests a counterexample for each of the others."""
PARAMS = {'v': 45 / 8}
ANSWER = '4'
VARIANTS = [{'v': 45 / 4}]


def solve(v=45 / 8):
    return '4' if abs((1 + 2 / 3) / (2 / 3) ** 3 - v) < 1e-9 else 'ไม่มี'


def check(v=45 / 8):
    one = abs(sum(2 ** k for k in range(50)) - sum(2 ** k for k in range(51))) < 1
    two = abs((1 - 1 / 10 ** 6) - (1 - 1 / 10 ** 7)) > 1e-3     # −1/n rises and still settles

    def a(n):
        return 1 if n % 2 else (n + 1) / (n * n + 3)
    three = abs(a(10 ** 6) - a(10 ** 6 + 1)) < 1e-3
    p, step, s = 1, 4, 0.0
    for k in range(80):                         # 1, 5, 12, 22, 35, …: the steps grow by 3
        s += p / 3 ** k
        p, step = p + step, step + 3
    return ', '.join(str(i) for i, x in enumerate((one, two, three, abs(s - v) < 1e-9), 1) if x) or 'ไม่มี'
