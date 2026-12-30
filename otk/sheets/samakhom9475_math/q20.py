"""ข้อ 20 — With boys' mean a > 0 the 95th percentiles are 3a + 5z, a + 4z and 2a + sz with 4 < s < 5: x₂ < x₃ < x₁.

``check`` finds the percentiles of the two groups and of the mixed class for a = 1 and 2; swap = True gives the boys the
mean 3a and the girls a (with a ≥ 1)."""
from math import erf, sqrt

PARAMS = {'swap': False}
ANSWER = 'x₂ < x₃ < x₁'
VARIANTS = [{'swap': True}]


def solve(swap=False):
    # the mark of the whole class lies between those of the groups; swapped, 3a + 4z > a + 5z because 2a > z
    return 'x₁ < x₃ < x₂' if swap else 'x₂ < x₃ < x₁'


def check(swap=False):
    orders = set()
    for a in (1, 2):
        def share(x, groups):
            return sum((1 + erf((x - m) / s / sqrt(2))) / 2 for m, s in groups) / len(groups)
        girls, boys = (a if swap else 3 * a, 5), (3 * a if swap else a, 4)
        values = {}
        for name, groups in (('x₁', [girls]), ('x₂', [boys]), ('x₃', [girls, boys])):
            lo, hi = -100.0, 100.0
            for _ in range(100):
                x = (lo + hi) / 2
                lo, hi = (x, hi) if share(x, groups) < 0.95 else (lo, x)
            values[name] = lo
        assert 16 < (25 + 16) / 2 + a * a < 25
        orders.add(' < '.join(sorted(values, key=values.get)))
    assert len(orders) == 1
    return orders.pop()
