"""ข้อ 38 — ||aₙ| − |L|| ≤ |aₙ − L|. Against the others: Σ1/n from 1/n, (−1)ⁿ, −1/n, and r = 2.

``check`` runs these examples."""
PARAMS = {'back': False}                        # 3 the other way round: |aₙ| converges, so aₙ does
ANSWER = '3'
VARIANTS = [{'back': True}]


def solve(back=False):
    return 'ไม่มี' if back else '3'


def check(back=False):
    def settles(f):
        v = [f(n) for n in (10 ** 6, 10 ** 6 + 1, 10 ** 7, 10 ** 7 + 1)]
        return max(v) - min(v) < 1e-5
    seqs = (lambda n: 1 / n, lambda n: (-1) ** n, lambda n: -1 / n, lambda n: (-1) ** n / n - 2, lambda n: n)
    one = sum(1 / n for n in range(1001, 2001)) < 0.1       # Σ1/n should settle, but each doubling adds about 0.69
    two = all(abs(f(10 ** 6)) > 1000 for f in seqs if not settles(f))
    pairs = [(settles(f), settles(lambda n, f=f: abs(f(n)))) for f in seqs]
    three = all(a for a, b in pairs if b) if back else all(b for a, b in pairs if a)
    rising = [f for f in seqs if all(f(n) < f(n + 1) for n in range(1, 50))]
    four = all(not settles(f) for f in rising)
    five = all(abs(sum(r ** k for k in range(60)) - 1 / (1 - r)) < 1e-3 for r in (0.5, -0.5, 2))
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four, five), 1) if v) or 'ไม่มี'
