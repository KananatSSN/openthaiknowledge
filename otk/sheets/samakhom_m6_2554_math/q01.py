"""ข้อ 1 — the first bracket is q ∧ (p ∨ r) and the second q ∧ (p ∨ ~r), so together they are q.

``last`` is the ~r beside q in the first bracket. The answer lists the choices that are equivalent. ``check`` uses a truth table."""
from itertools import product

PARAMS = {'last': '~r'}
ANSWER = (2,)
VARIANTS = [{'last': 'r'}, {'last': 'p'}, {'last': 'q'}]


def solve(last):
    # each statement is the set of its true rows, as bits of a number
    P, Q, R, ALL = 0b11110000, 0b11001100, 0b10101010, 0b11111111
    other = {'~r': ALL ^ R, 'r': R, 'p': P, 'q': Q}[last]
    whole = (Q | R) & (P | R) & (Q | other) | (Q | ALL ^ P) & (P | ALL ^ R) & (Q | P)
    return tuple(i for i, v in enumerate((P, Q, R, Q | R), 1) if v == whole)


def check(last):
    good = [True] * 4
    for p, q, r in product((True, False), repeat=3):
        other = {'~r': not r, 'r': r, 'p': p, 'q': q}[last]
        whole = ((q or r) and (p or r) and (q or other)) or ((q or not p) and (p or not r) and (q or p))
        for i, v in enumerate((p, q, r, q or r)):
            good[i] &= v == whole
    return tuple(i for i, g in enumerate(good, 1) if g)
