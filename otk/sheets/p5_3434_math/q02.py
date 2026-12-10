"""ข้อ 2 — in ABBC + BB8 = A45A with distinct digits other than 4, 5 and 8, both solutions (1223 + 228 = 1451 and 7229 + 228 = 7457) have B = 2 (option 3).

The puzzle is ABBC + BB d = A s1 s2 A, and the letters avoid d, s1 and s2. The answer is B when every solution agrees on it, else None. ``solve`` tries every assignment of A, B, C. ``check`` goes column by column: the units fix C from A and d, the tens and hundreds fix B through the carries."""

PARAMS = {'d': 8, 's1': 4, 's2': 5}
ANSWER = 2
VARIANTS = [{'d': 3}, {'s1': 6, 's2': 7}, {'d': 9, 's1': 2, 's2': 3}]


def solve(d=8, s1=4, s2=5):
    from itertools import permutations
    digits = [x for x in range(10) if x not in (d, s1, s2)]
    bs = set()
    for A, B, C in permutations(digits, 3):
        if A and 1000 * A + 110 * B + C + 110 * B + d == 1000 * A + 100 * s1 + 10 * s2 + A:
            bs.add(B)
    return bs.pop() if len(bs) == 1 else None


def check(d=8, s1=4, s2=5):
    bs = set()
    for A in range(1, 10):
        C = (A - d) % 10
        c1 = (C + d) // 10
        for B in range(10):
            t = 2 * B + c1
            if t % 10 != s2:
                continue
            h = 2 * B + t // 10
            if h % 10 != s1 or A + h // 10 != A:
                continue
            if len({A, B, C}) == 3 and not {A, B, C} & {d, s1, s2}:
                bs.add(B)
    return bs.pop() if len(bs) == 1 else None
