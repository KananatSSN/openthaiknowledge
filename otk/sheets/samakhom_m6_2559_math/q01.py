"""ข้อ 1 — 80 − 27 = 53 have Bulbasaur or Charmander, so 45 + 28 − 53 = 20 have both, and 20 − 6 = 14 of them no Squirtle.

``some``, ``B``, ``C``, ``S``, ``only`` and ``every`` are the printed percentages. ``check`` tries the parts of the diagram."""
PARAMS = {'some': 80, 'B': 45, 'C': 28, 'S': 46, 'only': 27, 'every': 6}
ANSWER = 14
VARIANTS = [{'some': 75}, {'every': 9}, {'B': 40, 'C': 30, 'some': 78}]


def solve(some, B, C, S, only, every):
    return B + C - (some - only) - every


def check(some, B, C, S, only, every):
    out = set()
    for bc in range(min(B, C) - every + 1):
        for bs in range(S - only - every + 1):
            cs = S - only - every - bs
            b, c = B - bc - bs - every, C - bc - cs - every
            if b >= 0 and c >= 0 and b + c + bc + bs + cs + only + every == some:
                out.add(bc)
    return out.pop() if len(out) == 1 else None
