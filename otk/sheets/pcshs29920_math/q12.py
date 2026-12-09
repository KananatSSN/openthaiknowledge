"""ข้อ 2.2 — 4A9B × 11 = 5052B forces B = 3 and A = 5 (4593 × 11 = 50523): A + B = 8.

The answer is A + B. ``solve`` uses the column addition of n + 10n; ``check`` tries every pair of digits."""

PARAMS = {'pat': ('4', 'A', '9', 'B'), 'res': ('5', '0', '5', '2', 'B'), 'm': 11}
ANSWER = 8
VARIANTS = [{'pat': ('3', 'A', '6', 'B'), 'res': ('4', '0', '4', '4', 'B')}, {'pat': ('2', 'A', '1', 'B'), 'res': ('2', '5', '4', '4', 'B')}, {'pat': ('6', 'A', '5', 'B'), 'res': ('7', '4', '0', '4', 'B')}]
NOTE = 'Variants rewrite the digits so that a solution exists.'


def solve(pat=('4', 'A', '9', 'B'), res=('5', '0', '5', '2', 'B'), m=11):
    out = set()
    for A in range(10):
        n_lo = int("".join(str(A) if c == "A" else ("0" if c == "B" else c) for c in pat))
        for B in range(10):
            n = n_lo + B
            if str(n * m).zfill(len(res)) == "".join(str(A) if c == "A" else (str(B) if c == "B" else c) for c in res):
                out.add(A + B)
    return out.pop() if len(out) == 1 else tuple(sorted(out))


def check(pat=('4', 'A', '9', 'B'), res=('5', '0', '5', '2', 'B'), m=11):
    from itertools import product
    out = set()
    for A, B in product(range(10), repeat=2):
        sub = {"A": A, "B": B}
        val = lambda t: sum(int(sub.get(c, c)) * 10 ** (len(t) - 1 - i) for i, c in enumerate(t))
        if val(pat) * m == val(res):
            out.add(A + B)
    return out.pop() if len(out) == 1 else tuple(sorted(out))
