"""ข้อ 26 — A ∪ B ∪ C has 44 − 9 = 35 members, and 35 − 19 = 16 of them are outside B.

``U``, ``B`` and ``none`` are the 44, 19 and 9; ``ac`` = 3 is n[(A ∩ C) − B] and ``a`` = 6 is n[A only]. ``check`` finds how many
are in C only."""
PARAMS = {'U': 44, 'B': 19, 'none': 9, 'ac': 3, 'a': 6}
ANSWER = 16
VARIANTS = [{'U': 50}, {'B': 21, 'none': 5}, {'ac': 1, 'none': 12}]


def solve(U, B, none, ac, a):
    return U - none - B


def check(U, B, none, ac, a):
    c = next(c for c in range(U + 1) if a + ac + c + B + none == U)
    return a + ac + c
