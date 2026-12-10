"""ข้อ 25 — filling the table: pork 10 + 13 = 23 like, fish 6 + 15 = 21, chicken 14 + 12 = 26 dislike. 23/40 = 57.5%, not 57%
(statement 2 is false); the others hold.

The answer is the false statement. ``t`` holds the printed cells (boys dislike pork, girls dislike pork, boys dislike fish, girls
like fish, boys like chicken, girls dislike chicken). ``check`` builds the pupils one by one."""

from fractions import Fraction

PARAMS = {'boys': 22, 'girls': 18, 't': (12, 5, 16, 15, 8, 12)}
ANSWER = 2
VARIANTS = [{'t': (12, 5, 16, 15, 8, 14)}, {'t': (12, 5, 14, 15, 8, 12)}, {'t': (13, 5, 16, 15, 8, 12)}]


def solve(boys=22, girls=18, t=(12, 5, 16, 15, 8, 12)):
    bp, gp = boys - t[0], girls - t[1]
    bf, gf = boys - t[2], t[3]
    bc_d, gc_d = boys - t[4], t[5]
    gc = girls - t[5]
    sts = [bp + gp > bf + gf, Fraction(100 * (bp + gp), boys + girls) == 57, Fraction(100 * (bc_d + gc_d), boys + girls) == 65, bf == gc]
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else tuple(bad)


def check(boys=22, girls=18, t=(12, 5, 16, 15, 8, 12)):
    pupils = [("b", i) for i in range(boys)] + [("g", i) for i in range(girls)]
    like = {}
    for s, i in pupils:
        like[(s, i)] = {"pork": i >= (t[0] if s == "b" else t[1]), "fish": (i >= t[2]) if s == "b" else (i < t[3]),
                        "chicken": (i < t[4]) if s == "b" else (i >= t[5])}
    cnt = lambda f: sum(1 for p in pupils if f(p))
    n = len(pupils)
    pork = cnt(lambda p: like[p]["pork"])
    fish = cnt(lambda p: like[p]["fish"])
    sts = [pork > fish, abs(100 * pork / n - 57) < 1e-9, abs(100 * cnt(lambda p: not like[p]["chicken"]) / n - 65) < 1e-9,
           cnt(lambda p: p[0] == "b" and like[p]["fish"]) == cnt(lambda p: p[0] == "g" and like[p]["chicken"])]
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else tuple(bad)
