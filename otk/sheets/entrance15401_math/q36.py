"""ข้อ 36 — The odd terms stay at 1 and the even terms go to 0: there is no limit.

``check`` compares far terms with the options."""
PARAMS = {'odd': 1}                             # the terms with odd n
ANSWER = '5'
VARIANTS = [{'odd': 0}]


def solve(odd=1):
    return '2' if odd == 0 else '5'


def check(odd=1):
    v = [odd if n % 2 else n / (1 + n * n) for n in range(10 ** 6, 10 ** 6 + 50)]
    return ', '.join(str(i) for i, L in enumerate((1, 0), 1) if all(abs(t - L) < 1e-5 for t in v)) or '5'
