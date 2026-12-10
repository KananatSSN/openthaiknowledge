"""ข้อ 40 — aₙ + ibₙ = Σ e^(ikπ/12) has modulus |sin((n + 1)π/24)/sin(π/24)|, largest when (n + 1)π/24 = π/2: n = 11 (option 1).

The answer is the option. ``ns`` are the options' n; ``step`` is the angle step's denominator (12). ``check`` adds the sums
directly."""

PARAMS = {'ns': (11, 12, 13, 14, 15), 'step': 12}
ANSWER = 1
VARIANTS = [{'ns': (12, 13, 14, 15, 11)}, {'step': 8, 'ns': (5, 6, 7, 8, 9)}, {'ns': (8, 9, 10)}]


def solve(ns=(11, 12, 13, 14, 15), step=12):
    import math
    v = [(math.sin((n + 1) * math.pi / (2 * step)) / math.sin(math.pi / (2 * step))) ** 2 for n in ns]
    top = max(v)
    good = [i + 1 for i, x in enumerate(v) if abs(x - top) < 1e-9]
    return good[0] if len(good) == 1 else tuple(good)


def check(ns=(11, 12, 13, 14, 15), step=12):
    import math
    v = []
    for n in ns:
        a = sum(math.cos(k * math.pi / step) for k in range(n + 1))
        b = sum(math.sin(k * math.pi / step) for k in range(n + 1))
        v.append(a * a + b * b)
    top = max(v)
    good = [i + 1 for i, x in enumerate(v) if abs(x - top) < 1e-9]
    return good[0] if len(good) == 1 else tuple(good)
