"""ข้อ 20 — A ∩ B = {a} and A ∪ B = {a, {a}} are both elements and subsets of C: all four statements hold.

``check`` builds the sets; last = False leaves {a, {a}} out of C. The answer lists the true statements."""
PARAMS = {'last': True}
ANSWER = '1, 2, 3, 4'
VARIANTS = [{'last': False}]


def solve(last=True):
    return '1, 2, 3, 4' if last else '1, 3, 4'


def check(last=True):
    A = frozenset(['a'])
    B = frozenset(['a', A])
    C = frozenset(['a', A, B] if last else ['a', A])
    return ', '.join(k for k, ok in zip('1234', (A & B in C, A | B in C, A & B <= C, A | B <= C)) if ok)
