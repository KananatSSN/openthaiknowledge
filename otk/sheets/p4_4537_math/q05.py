"""ข้อ 5 — 21,440 to the nearest thousand is 21,000 (option 3); 9,498,215 rounds to 9,000,000, 175,490 to 200,000 and 52,985 to 50,000.

Each option is (number, place, claimed rounding). The answer is the 1-based option whose rounding (half up) is right. ``check`` rounds by looking at the next digit down."""

PARAMS = {'opts': [(9498215, 1000000, 9400000), (175490, 100000, 100000), (21440, 1000, 21000), (52985, 10000, 60000)]}
ANSWER = 3
VARIANTS = [{'opts': [(52985, 10000, 60000), (21440, 1000, 21000), (175490, 100000, 100000), (9498215, 1000000, 9400000)]}, {'opts': [(9498215, 1000000, 9000000), (175490, 100000, 100000), (21540, 1000, 21000), (52985, 10000, 60000)]}, {'opts': [(9498215, 1000000, 9400000), (175490, 100000, 200000), (21440, 1000, 22000), (52985, 10000, 60000)]}]


def solve(opts=[(9498215, 1000000, 9400000), (175490, 100000, 100000), (21440, 1000, 21000), (52985, 10000, 60000)]):
    ok = [i + 1 for i, (x, p, c) in enumerate(opts) if (x + p // 2) // p * p == c]
    return ok[0] if len(ok) == 1 else None


def check(opts=[(9498215, 1000000, 9400000), (175490, 100000, 100000), (21440, 1000, 21000), (52985, 10000, 60000)]):
    ok = []
    for i, (x, p, c) in enumerate(opts):
        down = x - x % p
        r = down + p if x // (p // 10) % 10 >= 5 else down
        if r == c:
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
