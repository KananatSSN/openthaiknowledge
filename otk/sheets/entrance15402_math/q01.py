"""ข้อ 1 — (D − B) ∩ (D − C) = {c, d} ∩ {a} = ∅, a subset of every set. 1 is {{a}}, 2 is ∅, 4 is {a, b}; none of them fits M.

``check`` builds the sets."""
PARAMS = {'braces': True}                       # {A ∩ B} ∈ M in statement 1, or A ∩ B ∈ M
ANSWER = '3'
VARIANTS = [{'braces': False}]


def solve(braces=True):
    return '3' if braces else '1, 3'


def check(braces=True):
    A, B, C, D = (frozenset(x) for x in ('a', 'ab', 'bcd', 'abcd'))
    M = {A, B, C}
    t = ((frozenset({A & B}) if braces else A & B) in M, frozenset({D - A}) & D in M, (D - B) & (D - C) <= M, B | (D - C) <= M)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)
