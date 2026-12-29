"""ข้อ 5 — The difference of two rationals is rational; two irrationals such as √2 + 1 and √2 can differ by a rational, so only (ก) holds.

``op`` is the operation in both statements. The answer lists the statements that always hold.
``check`` works out p + q√2 for many pairs."""
from itertools import product

PARAMS = {'op': '-'}
ANSWER = 'ก'
VARIANTS = [{'op': 'first times 2'}]


def solve(op='-'):
    return 'ก' if op == '-' else 'ก, ข'      # doubling one number keeps its kind


def check(op='-'):
    numbers = list(product(range(-3, 4), repeat=2))      # (p, q) is p + q√2, irrational when q ≠ 0
    rational = [n for n in numbers if n[1] == 0]
    irrational = [n for n in numbers if n[1]]

    def work(m, n):
        return (m[0] - n[0], m[1] - n[1]) if op == '-' else (2 * m[0], 2 * m[1])
    true = []
    if all(work(m, n)[1] == 0 for m in rational for n in rational if m != n):
        true.append('ก')
    if all(work(m, n)[1] != 0 for m in irrational for n in irrational if m != n):
        true.append('ข')
    return ', '.join(true)
