"""ข้อ 1 — ก fails for A = ∅, B = {1}; ข fails for C = ∅, A = {1}, B = ∅; in ค the right side is (A ∪ B) ∩ C. None holds.

A statement is (premise or None, conclusion); each is (left, '=' or '<', right) with '<' for ⊂ and nested tuples for
∪ '|', ∩ '&', '-'. The answer names the true statements. ``solve`` asks where one element can lie (a failing conclusion
fails at some element, and the premise still holds there); ``check`` tries all subsets of a two-element set."""
from itertools import product

_CUT = ('&', 'A', 'B')
PARAMS = {'claims': (((('-', 'A', 'B'), '=', None), ('A', '=', 'B')),
                     ((('-', 'C', _CUT), '=', ('-', 'C', 'B')), ('A', '<', 'B')),
                     (None, (('&', _CUT, 'C'), '=', ('&', ('&', ('|', 'A', 'B'), 'C'), ('|', _CUT, 'C')))))}
ANSWER = 'ไม่มี'
VARIANTS = [{'claims': (((('-', 'A', 'B'), '=', None), ('A', '<', 'B')), (None, (_CUT, '<', ('|', 'A', 'C'))),
                        (None, (('-', 'A', 'B'), '=', ('-', 'B', 'A'))))},
            {'claims': (((_CUT, '=', 'A'), ('A', '<', 'B')), ((_CUT, '=', None), ('A', '=', 'B')),
                        (None, (('-', 'A', ('|', 'B', 'C')), '=', ('&', ('-', 'A', 'B'), ('-', 'A', 'C')))))},
            {'claims': ((None, (('-', 'A', 'B'), '<', 'B')), (None, (('-', 'A', _CUT), '=', ('-', 'A', 'B'))),
                        ((('|', 'A', 'C'), '=', ('|', 'B', 'C')), ('A', '=', 'B')))}]


def solve(claims):
    def inside(e, env):
        if e is None:
            return False
        if isinstance(e, str):
            return env[e]
        a, b = inside(e[1], env), inside(e[2], env)
        return {'|': a or b, '&': a and b, '-': a and not b}[e[0]]

    def holds(s, env):
        a, b = inside(s[0], env), inside(s[2], env)
        return a == b if s[1] == '=' else (not a or b)
    spots = [dict(zip('ABC', t)) for t in product((True, False), repeat=3)]
    good = [all(holds(c, e) for e in spots if p is None or holds(p, e)) for p, c in claims]
    return ''.join(n for n, g in zip('กขค', good) if g) or 'ไม่มี'


def check(claims):
    subsets = [frozenset(), frozenset({0}), frozenset({1}), frozenset({0, 1})]

    def build(e, env):
        if e is None:
            return frozenset()
        if isinstance(e, str):
            return env[e]
        a, b = build(e[1], env), build(e[2], env)
        return a | b if e[0] == '|' else a & b if e[0] == '&' else a - b
    out = ''
    for name, (p, c) in zip('กขค', claims):
        ok = True
        for t in product(subsets, repeat=3):
            env = dict(zip('ABC', t))
            test = lambda s: build(s[0], env) == build(s[2], env) if s[1] == '=' else build(s[0], env) <= build(s[2], env)
            if (p is None or test(p)) and not test(c):
                ok = False
        out += name if ok else ''
    return out or 'ไม่มี'
