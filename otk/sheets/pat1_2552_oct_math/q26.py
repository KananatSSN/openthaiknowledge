"""ข้อ 26 — the pairs share 9, 10 and 5; 9 + 22 − t = 28 gives t = 3 in all three. 54 − 24 + 3 = 33.

``last`` is n((A ∩ B) ∪ C). ``check`` fills the seven regions."""
PARAMS = {'last': 28}
ANSWER = 33
VARIANTS = [{'last': 27}, {'last': 29}, {'last': 26}]


def solve(last):
    ab, bc, ac = 15 + 17 - 23, 17 + 22 - 29, 15 + 22 - 32
    return 15 + 17 + 22 - ab - bc - ac + (ab + 22 - last)


def check(last):
    out = set()
    for t in range(16):
        for ab in range(16 - t):
            for ac in range(16 - t - ab):
                for bc in range(18 - t - ab):
                    a, b, c = 15 - t - ab - ac, 17 - t - ab - bc, 22 - t - ac - bc
                    if min(a, b, c) < 0:
                        continue
                    every = a + b + c + ab + ac + bc + t
                    if every - c == 23 and every - a == 29 and every - b == 32 and every - a - b == last:
                        out.add(every)
    return out.pop() if len(out) == 1 else None
