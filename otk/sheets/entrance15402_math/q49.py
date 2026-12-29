"""ข้อ 49 — Q₃ = 60.5 + 10·6/10 = 66.5 and D₉ = 70.5 + 10·5/10 = 75.5; 9 of 120 marks is 7.5%.

``check`` finds the places by counting along the classes."""
PARAMS = {'full': 120}
ANSWER = 7.5
VARIANTS = [{'full': 100}]
_F = (2, 5, 8, 24, 10, 10, 1)


def solve(full=120):
    return ((70.5 + 10 * (54 - 49) / 10) - (60.5 + 10 * (45 - 39) / 10)) * 100 / full


def check(full=120):
    x = []                                      # the marks spread evenly over the ends of their classes
    for k, f in enumerate(_F):
        x += [20.5 + 10 * k + 10 * (j + 1) / f for j in range(f)]
    return (x[53] - x[44]) * 100 / full
