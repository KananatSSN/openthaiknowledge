"""ข้อ 1.1 — 6·D must end in 4, so D is 4 or 9; only 146 × 9 = 1314 has the shape ABA4: A = 1, B = 3 and 2D − (A + B) = 14.

The answer is 2D − (A + B). ``pat`` is the multiplicand's tens and units and ``end`` the product's last digit. ``solve`` narrows D by
the units digit; ``check`` tries every digit triple."""

PARAMS = {'pat': (4, 6), 'end': 4}
ANSWER = 14
VARIANTS = [{'pat': (2, 4), 'end': 6}, {'pat': (1, 3), 'end': 9}, {'pat': (5, 5), 'end': 5}]
NOTE = 'Variants rewrite the digits so that the shape still has a solution.'


def solve(pat=(4, 6), end=4):
    out = set()
    for D in range(1, 10):
        if pat[1] * D % 10 != end:
            continue
        for A in range(1, 10):
            p = (100 * A + 10 * pat[0] + pat[1]) * D
            s = str(p)
            if len(s) == 4 and s[0] == s[2] == str(A) and s[3] == str(end):
                out.add(2 * D - (A + int(s[1])))
    return out.pop() if len(out) == 1 else tuple(sorted(out))


def check(pat=(4, 6), end=4):
    from itertools import product
    out = set()
    for A, B, D in product(range(10), repeat=3):
        if A and (100 * A + 10 * pat[0] + pat[1]) * D == 1000 * A + 100 * B + 10 * A + end:
            out.add(2 * D - (A + B))
    return out.pop() if len(out) == 1 else tuple(sorted(out))
