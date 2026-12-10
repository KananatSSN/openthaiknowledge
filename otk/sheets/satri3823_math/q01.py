"""ข้อ 1 — 6·B must end in 4, so B is 4 or 9; only 146 × 9 = 1314 has the shape ACA4: A = 1, B = 9, C = 3. Only A + B + C = 13 holds
(option 2).

The answer is the true statement. ``check`` tries every digit triple."""

PARAMS = {'pat': (4, 6), 'end': 4}
ANSWER = 2
VARIANTS = [{'pat': (2, 4), 'end': 6}, {'pat': (1, 3), 'end': 9}, {'pat': (5, 5), 'end': 5}]
NOTE = 'Variants rewrite the digits so the shape still has one solution.'


def solve(pat=(4, 6), end=4):
    sols = []
    for B in range(1, 10):
        if pat[1] * B % 10 != end:
            continue
        for A in range(1, 10):
            s = str((100 * A + 10 * pat[0] + pat[1]) * B)
            if len(s) == 4 and s[0] == s[2] == str(A) and s[3] == str(end) and len({A, B, int(s[1])}) == 3:
                sols.append((A, B, int(s[1])))
    if len(sols) != 1:
        return None
    A, B, C = sols[0]
    sts = [B % 2 == 0, A + B + C == 13, A > B, B < A + C]
    ok = [i + 1 for i, x in enumerate(sts) if x]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(pat=(4, 6), end=4):
    from itertools import permutations
    sols = [(A, B, C) for A, B, C in permutations(range(10), 3)
            if A and (100 * A + 10 * pat[0] + pat[1]) * B == 1010 * A + 100 * C + end]
    if len(sols) != 1:
        return None
    A, B, C = sols[0]
    sts = [B % 2 == 0, A + B + C == 13, A > B, B < A + C]
    ok = [i + 1 for i, x in enumerate(sts) if x]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
