"""ข้อ 34 — The kth base is 3^(1/k), whose logarithm of 3 is k: 1 + 2 + … + n.

``check`` adds the logarithms for n up to 7."""
from math import log, log10

PARAMS = {'root': True}                         # the bases are kth roots of 3, or powers 3ᵏ
ANSWER = '4'
VARIANTS = [{'root': False}]


def solve(root=True):
    return '4' if root else 'ไม่มี'


def check(root=True):
    opts = (lambda n: (n + 1) * log10(3) / 2, lambda n: n * (n + 1) * log10(3) / 2, lambda n: (n + 1) / 2, lambda n: n * (n + 1) / 2)

    def total(n):
        return sum(log(3) / log(3 ** (1 / k) if root else 3 ** k) for k in range(1, n + 1))
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if all(abs(o(n) - total(n)) < 1e-9 for n in range(2, 8))) or 'ไม่มี'
