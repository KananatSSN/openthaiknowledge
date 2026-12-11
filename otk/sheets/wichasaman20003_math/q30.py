"""ข้อ 30 — the positive integer coefficients add to 10, so each is below 10 (or P is a single term 10xⁿ, impossible here) and they are
the digits of P(10) = 2116: P = 2x³ + x² + x + 6, P(−1) = 4.

The answer is P(−1). ``solve`` reads the digits; ``check`` searches all coefficient lists with sum P(1)."""

PARAMS = {'s': 10, 'v': 2116}
ANSWER = 4
VARIANTS = [{'s': 7, 'v': 1123}, {'s': 12, 'v': 30207}, {'s': 9, 'v': 9}]


def solve(s=10, v=2116):
    digits = [int(ch) for ch in str(v)][::-1]
    assert sum(digits) == s
    return sum(d * (-1) ** i for i, d in enumerate(digits))


def check(s=10, v=2116):
    hits = set()

    def walk(i, rest, val, alt):
        place = 10 ** i
        if rest == 0:
            if val == v:
                hits.add(alt)
            return
        if place > v:
            return
        for c in range(0, rest + 1):
            walk(i + 1, rest - c, val + c * place, alt + c * (-1) ** i)
    walk(0, s, 0, 0)
    return hits.pop() if len(hits) == 1 else None
