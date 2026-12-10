"""ข้อ 16 — T = A = √2 ≈ 1.4142, R ≈ 1.4422, I ≈ 1.3797, M ≈ 1.3480: statements 1 and 2 hold, 3 fails (A > I): 2 true.

The answer is the count of true statements. ``solve`` compares by raising to common powers; ``check`` uses floats."""

PARAMS = {'chains': (('M', 'I', 'A', 'R'), ('M', 'I', 'T', 'R'), ('M', 'A', 'I', 'R'))}
ANSWER = 2
VARIANTS = [{'chains': (('M', 'I', 'A', 'R'),)}, {'chains': (('R', 'T'), ('I', 'M'))}, {'chains': (('M', 'I'), ('I', 'A'), ('A', 'R'), ('T', 'R'))}]
NOTE = 'T and A are equal (both √2), so no strict chain can put one before the other.'


def solve(chains=(('M', 'I', 'A', 'R'), ('M', 'I', 'T', 'R'), ('M', 'A', 'I', 'R'))):
    base = {"T": 2, "R": 3, "A": 4, "I": 5, "M": 6}
    # x^(1/x) < y^(1/y)  <=>  x^y < y^x
    lt = lambda p, q: base[p] ** base[q] < base[q] ** base[p]
    return sum(all(lt(p, q) for p, q in zip(c, c[1:])) for c in chains)


def check(chains=(('M', 'I', 'A', 'R'), ('M', 'I', 'T', 'R'), ('M', 'A', 'I', 'R'))):
    base = {"T": 2, "R": 3, "A": 4, "I": 5, "M": 6}
    val = {k: v ** (1 / v) for k, v in base.items()}
    return sum(all(val[q] - val[p] > 1e-12 for p, q in zip(c, c[1:])) for c in chains)
