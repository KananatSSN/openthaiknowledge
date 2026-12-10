"""ข้อ 24 — the mean a is a score, so 23/n is an integer: n = 23 and a = 1; with 23 points among 23 students and modes exactly {1, b}, the
counts (8, 8, 6, 1) for scores 0–3 leave 22 students below 3, the most possible.

The answer is the maximum for total T and full marks M. ``solve`` tries class sizes dividing T; ``check`` tries all score counts."""

PARAMS = {'T': 23, 'M': 3}
ANSWER = 22
VARIANTS = [{'T': 19}, {'T': 29}, {'T': 17}]


def solve(T=23, M=3):
    best = None
    for n in range(1, T + 1):
        if T % n:
            continue
        a = T // n
        if a > M:
            continue
        def rec(score, left_n, left_t, counts):
            nonlocal best
            if score > M:
                if left_n == 0 and left_t == 0:
                    top = max(counts)
                    modes = [s for s, c in enumerate(counts) if c == top]
                    if len(modes) == 2 and a in modes:
                        val = n - counts[M]
                        best = val if best is None else max(best, val)
                return
            for c in range(left_n + 1):
                if c * score > left_t:
                    break
                rec(score + 1, left_n - c, left_t - c * score, counts + [c])
        rec(0, n, T, [])
    return best


def check(T=23, M=3):
    from itertools import product
    best = None
    for counts in product(range(T + 1), repeat=M + 1):
        n = sum(counts)
        if n == 0 or sum(s * c for s, c in enumerate(counts)) != T or T % n:
            continue
        a = T // n
        top = max(counts)
        modes = [s for s, c in enumerate(counts) if c == top]
        if len(modes) == 2 and a in modes:
            best = n - counts[M] if best is None else max(best, n - counts[M])
    return best
