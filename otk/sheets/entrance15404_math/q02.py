"""ข้อ 2 — The terms are −½, −¼, −⅛, … of logₐ b, with the sum −logₐ b = logₐ(1/b) = 2 log_{1/a²} b: 2 and 4 are equal and both right. (The key has 4.)

``check`` adds terms."""
from math import log, log10

PARAMS = {'q': 2}                               # the exponents q, q², q³, …
ANSWER = '2, 4'
VARIANTS = [{'q': 3}]


def solve(q=2):
    s = -1 / (q - 1)                            # times logₐ b
    return ', '.join(str(i) for i, v in ((2, -1), (3, -2), (4, -1)) if abs(v - s) < 1e-12) or 'ไม่มี'


def check(q=2):
    ok = {'1', '2', '3', '4'}
    for a in (3, 7):
        for b in (0.4, 2, 5):
            s = sum(log(b) / log(1 / a ** q ** k) for k in range(1, 6)) + sum(-log(b) / log(a) / q ** k for k in range(6, 80))
            for i, v in enumerate((log10(b) / (a - 1), log(1 / b) / log(a), 2 * log(b) / log(1 / a), 2 * log(b) / log(1 / a ** 2)), 1):
                if abs(v - s) > 1e-9:
                    ok.discard(str(i))
    return ', '.join(sorted(ok)) or 'ไม่มี'
