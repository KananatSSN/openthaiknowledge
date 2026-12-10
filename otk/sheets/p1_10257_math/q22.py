"""ข้อ 22 — each small square counts 4 (1 → 4, 4 → 16, 6 → 24), so 8 squares make 32.

The rule is read from the three examples. The answer is 4 × the squares in a 2 × c grid. ``check`` finds the rule's multiplier from the examples first."""

PARAMS = {'rows': 2, 'cols': 4, 'examples': [(1, 4), (4, 16), (6, 24)]}
ANSWER = 32
VARIANTS = [{'cols': 5}, {'rows': 3}, {'rows': 1, 'cols': 7}]


def solve(rows=2, cols=4, examples=[(1, 4), (4, 16), (6, 24)]):
    return 4 * rows * cols


def check(rows=2, cols=4, examples=[(1, 4), (4, 16), (6, 24)]):
    k = {v // n for n, v in examples}
    assert len(k) == 1 and all(v % n == 0 for n, v in examples)
    return k.pop() * rows * cols
