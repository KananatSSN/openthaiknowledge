"""ข้อ 25 — the partial products 1813 = 259 × 7 and 10360 = 259 × 40 give 259 × 47; C + D + E = 9 + 4 + 7 = 20 (option 4).

The answer is the true statement. ``solve`` divides the partial products; ``check`` tries every distinct-digit multiplication."""

PARAMS = {'p1': 1813, 'p2': 10360}
ANSWER = 4
VARIANTS = [{'p1': 1036, 'p2': 7770}, {'p1': 1554, 'p2': 12950}, {'p1': 1813, 'p2': 7770}]


def solve(p1=1813, p2=10360):
    for abc in range(100, 1000):
        if p1 % abc == 0 and p2 % (10 * abc) == 0 and p1 // abc < 10 and p2 // (10 * abc) < 10:
            A, B, C = map(int, str(abc))
            D, E = p2 // (10 * abc), p1 // abc
            if len({A, B, C, D, E}) == 5 and D > 0:
                break
    else:
        return 0
    sts = [A + B + C == 15, A + C + D == 16, B + D + E == 10, C + D + E == 20]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(p1=1813, p2=10360):
    hits = []
    for A in range(1, 10):
        for B in range(10):
            for C in range(10):
                for D in range(1, 10):
                    for E in range(10):
                        if len({A, B, C, D, E}) < 5:
                            continue
                        n = 100 * A + 10 * B + C
                        if n * E == p1 and n * D * 10 == p2:
                            hits.append((A, B, C, D, E))
    if len(hits) != 1:
        return 0
    A, B, C, D, E = hits[0]
    sts = [A + B + C == 15, A + C + D == 16, B + D + E == 10, C + D + E == 20]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
