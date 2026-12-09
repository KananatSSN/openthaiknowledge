"""ข้อ 27 — sin 2x = cos x means cos x (2 sin x − 1) = 0: x = π/2, 3π/2, π/6, 5π/6 in [0, 2π], four crossings.

The answer is the count. ``half_turns`` is the interval [0, half_turns·π]. ``solve`` counts each family; ``check`` scans for sign
changes."""

PARAMS = {'half_turns': 2}
ANSWER = 4
VARIANTS = [{'half_turns': 1}, {'half_turns': 4}, {'half_turns': 3}]


def solve(half_turns=2):
    import math
    L = half_turns * math.pi
    fam = [(math.pi / 2, math.pi), (math.pi / 6, 2 * math.pi), (5 * math.pi / 6, 2 * math.pi)]
    return sum(1 for a, p in fam for k in range(100) if a + k * p <= L + 1e-12)


def check(half_turns=2):
    import math
    n = 200000
    L = half_turns * math.pi
    h = lambda x: math.sin(2 * x) - math.cos(x)
    xs = [L * i / n for i in range(n + 1)]
    return sum(1 for a, b in zip(xs, xs[1:]) if (h(a) > 0) != (h(b) > 0))
