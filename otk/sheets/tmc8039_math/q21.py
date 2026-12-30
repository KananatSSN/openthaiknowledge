"""ข้อ 21 — 2555 = 5 · 7 · 73; the possible sums are 85, 109, 373, 517 and 2557, so 85.

``check`` tries all triples; n is the product and the options stay the same."""
PARAMS = {'n': 2555}
ANSWER = (85,)
VARIANTS = [{'n': 2554}]


def solve(n=2555):
    divisors = [d for d in range(1, n + 1) if n % d == 0]
    sums = {a + b + n // (a * b) for a in divisors for b in divisors if n % (a * b) == 0}
    return tuple(s for s in (2556, 516, 372, 108, 85) if s in sums)


def check(n=2555):
    out = []
    for s in (2556, 516, 372, 108, 85):
        # t + m + c = s and tmc = n: for each t the other two solve a quadratic
        for t in range(1, s):
            if n % t == 0:
                p, q = s - t, n // t
                if any(m * (p - m) == q for m in range(1, p)):
                    out.append(s)
                    break
    return tuple(out)

