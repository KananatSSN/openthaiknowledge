"""ข้อ 2 — with 40 different heights each quarter holds 10 pupils: below 150 and above 165 are both 10, so statement 1 (more below 150)
is false; the others hold.

The answer is the false statement (a tuple if several). ``five`` is the box plot. ``solve`` counts quarters; ``check`` builds a data
set with that box plot (quartiles as medians of halves) and counts."""

PARAMS = {'n': 40, 'five': (140, 150, 160, 165, 170)}
ANSWER = 1
VARIANTS = [{'n': 80}, {'n': 20}, {'n': 48}]


def solve(n=40, five=(140, 150, 160, 165, 170)):
    q = n // 4
    below150, above165 = q, q
    sts = [below150 > above165, 2 * q == 2 * q, 2 * q == 20, 3 * q == 30, True]
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else tuple(bad)


def check(n=40, five=(140, 150, 160, 165, 170)):
    lo, q1, md, q3, hi = five
    q = n // 4
    data = ([lo + (q1 - 0.5 - lo) * i / (q - 1) for i in range(q)] + [q1 + 0.5 + (md - 1 - q1) * i / (q - 1) for i in range(q)]
            + [md + 0.25 + (q3 - 0.75 - md) * i / (q - 1) for i in range(q)] + [q3 + 0.5 + (hi - q3 - 0.5) * i / (q - 1) for i in range(q)])
    data.sort()
    h = n // 2
    med = lambda xs: (xs[len(xs) // 2 - 1] + xs[len(xs) // 2]) / 2
    assert len(set(data)) == n and abs(med(data[:h]) - q1) < 0.6 and abs(med(data[h:]) - q3) < 0.6 and data[0] == lo and data[-1] == hi
    cnt = lambda f: sum(1 for x in data if f(x))
    sts = [cnt(lambda x: x < q1) > cnt(lambda x: x > q3), cnt(lambda x: x < md) == cnt(lambda x: x > md),
           cnt(lambda x: q1 < x < q3) == 20, cnt(lambda x: x > q1) == 30, cnt(lambda x: x > hi) == 0]
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else tuple(bad)
