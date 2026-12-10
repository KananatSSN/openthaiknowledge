"""ข้อ 4 — distinct positive M, W, I, T with product 2565 = 3³·5·19: the sum is largest when three factors are as small as possible,
1 + 3 + 5 + 171 = 180, so (M + W + I + T)/2 = 90 (option 3).

The answer is the largest (M + W + I + T)/2. ``solve`` runs over increasing divisor triples a < b < c with a cofactor above c; ``check`` tries every ordered divisor triple.
"""

PARAMS = {"N": 2565}
ANSWER = 90.0
VARIANTS = [{"N": 210}, {"N": 1000}, {"N": 360}]


def _divs(N):
    return [d for d in range(1, N + 1) if N % d == 0]


def solve(N=2565):
    best = 0
    ds = _divs(N)
    for i, a in enumerate(ds):
        for b in ds[i + 1:]:
            rest = N // (a * b) if N % (a * b) == 0 else None
            if rest:
                for c in ds:
                    if c > b and rest % c == 0 and rest // c > c:
                        best = max(best, a + b + c + rest // c)
    return best / 2


def check(N=2565):
    best = 0
    ds = _divs(N)
    for a in ds:
        for b in ds:
            for c in ds:
                if N % (a * b * c) == 0:
                    d = N // (a * b * c)
                    if len({a, b, c, d}) == 4:
                        best = max(best, a + b + c + d)
    return best / 2
