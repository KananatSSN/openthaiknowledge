"""ข้อ 30 — DEF is 120 or 720, so E = 2 and BEH = 128, H = 8; but no product of three consecutive numbers has three digits with 8 in the
middle (120, 210, 336, 504, 720, 990). The conditions contradict each other.

``check`` tries all numbers; third = False drops condition 3 and gives the smallest and the largest sum."""
PARAMS = {'third': True}
ANSWER = 'ไม่มี'
VARIANTS = [{'third': False}]


def solve(third=True):
    if third:
        return 'ไม่มี'
    # B = 1, E = 2, H = 8, F = 0, C + J = 11, A + G ≡ D (mod 11), and A1C is a multiple of 8
    sums = [1000 * a + 100 + 10 * c + d + 200 + g + 80 + 11 - c for d in (1, 7) for a in range(1, 10) for c in (2, 6)
            for g in range(1, 10) if (100 * a + 10 + c) % 8 == 0 and (a + g - d) % 11 == 0]
    return (min(sums), max(sums))


def check(third=True):
    factorials, powers = {120, 720}, {2 ** m for m in range(1, 10)}
    triples = {n * (n + 1) * (n + 2) for n in range(1, 10)}
    sums = []
    for abc in range(112, 1000, 8):
        a, b, c = map(int, str(abc))
        if 0 in (a, b, c):
            continue
        for fact in factorials:
            d, e, f = map(int, str(fact))
            for ghj in range(100, 1000):
                g, h, j = map(int, str(ghj))
                if (100 * a + 10 * d + g) % 11 == 0 and 100 * b + 10 * e + h in powers and (100 * c + 10 * f + j) % 11 == 0:
                    if not third or ghj in triples:
                        sums.append(10 * abc + d + 100 * e + 10 * f + g + 10 * h + j)
    return (min(sums), max(sums)) if sums else 'ไม่มี'
