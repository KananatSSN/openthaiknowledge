"""ข้อ 23 — 6 · 16 + 5 · 7 + 2.

``check`` places the rings one after another; n is the 11 rings."""
PARAMS = {'n': 11}
ANSWER = 133
VARIANTS = [{'n': 13}]


def solve(n=11):
    large = (n + 1) // 2
    return 16 * large + 7 * (n - large) + 2


def check(n=11):
    end = 0                                      # the right end of the chain
    for k in range(n):
        outer = 9 if k % 2 else 18
        # a ring grips the ring before it with both thicknesses
        end = end - 2 * (k > 0) + outer
    return end

