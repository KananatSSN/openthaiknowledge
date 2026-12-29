"""ข้อ 22 — (a − b)ⁿ = 0 only for a − b = 0, whatever n is. c may be 0 in 2; (−1)² = 1²; two roots of one equation may differ.

``check`` tests the options with small numbers and every choice of c and n."""
PARAMS = {'zero': True}                         # c may be 0
ANSWER = '4'
VARIANTS = [{'zero': False}]


def solve(zero=True):
    return '4' if zero else '2, 4'


def check(zero=True):
    R = range(-3, 4)
    C = [c for c in R if c or zero]
    t = (lambda a, b: [a * b == b * a], lambda a, b: [a * c == b * c for c in C], lambda a, b: [a * a == b * b],
         lambda a, b: [(a - b) ** n == 0 for n in range(1, 6)], lambda a, b: [(x - a) * (x - b) == 0 for x in (a, b)])
    ok = []
    for i, f in enumerate(t, 1):
        if all(v == (a == b) for a in R for b in R for v in f(a, b)):
            ok.append(str(i))
    return ', '.join(ok)
