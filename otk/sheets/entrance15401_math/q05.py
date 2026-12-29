"""ข้อ 5 — Every ∀ turns into ∃ and back, and ~(p → q) is p ∧ ~q.

``check`` compares the options with the negation in small random worlds."""
from itertools import product

PARAMS = {'joint': 'if'}                        # (x > N) → (1/x < ε), or ∧
ANSWER = '4'
VARIANTS = [{'joint': 'and'}]


def solve(joint='if'):
    return '4' if joint == 'if' else 'ไม่มี'


def check(joint='if'):
    ok = {'1', '2', '3', '4', '5'}
    T = (0, 1)
    seed = 7
    for _ in range(300):                        # any two relations g(x, N) and s(x, ε) on two things
        seed = (seed * 1103515245 + 12345) % 2 ** 31
        w = seed >> 8
        g = {k: w >> i & 1 for i, k in enumerate(product(T, T))}
        s = {k: w >> i + 4 & 1 for i, k in enumerate(product(T, T))}

        def all_some_all(f):
            return all(any(all(f(g[x, n], s[x, e]) for x in T) for n in T) for e in T)

        def some_all_some(f):
            return any(all(any(f(g[x, n], s[x, e]) for x in T) for n in T) for e in T)
        want = not all_some_all((lambda p, q: not p or q) if joint == 'if' else (lambda p, q: p and q))
        got = (all_some_all(lambda p, q: p or not q), some_all_some(lambda p, q: not p or q), all_some_all(lambda p, q: p or q),
               some_all_some(lambda p, q: p and not q), some_all_some(lambda p, q: not p and q))
        ok -= {str(i) for i, v in enumerate(got, 1) if bool(v) != want}
    return ', '.join(sorted(ok)) or 'ไม่มี'
