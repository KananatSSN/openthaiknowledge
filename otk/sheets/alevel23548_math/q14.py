"""ข้อ 14 — 20,000(1.05)⁷ + x(1.05)⁴ = 80,000, so x = 80,000(1.05)⁻⁴ − 20,000(1.05)³.

``check`` runs the account year by year and matches the options; y is the year of the second deposit."""
PARAMS = {'y': 2569}
ANSWER = '80,000(1.05)⁻⁴ − 20,000(1.05)³ บาท'
VARIANTS = [{'y': 2570}]
UP = str.maketrans('-0123456789', '⁻⁰¹²³⁴⁵⁶⁷⁸⁹')


def show(a, b):
    return f'80,000(1.05){str(a).translate(UP)} − 20,000(1.05){str(b).translate(UP)} บาท'


def solve(y=2569):
    return show(y - 2573, y - 2566)


def check(y=2569):
    def final(x):
        money = 0
        for year in range(2566, 2573):
            money += 20000 * (year == 2566) + x * (year == y)
            money *= 1.05
        return money
    lo, hi = 0.0, 80000.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if final(x) < 80000 else (lo, x)
    fits = [(a, b) for a in range(-7, 8) for b in range(-7, 8) if abs(80000 * 1.05 ** a - 20000 * 1.05 ** b - lo) < 1e-6]
    assert len(fits) == 1
    return show(*fits[0])
