"""ข้อ 25 — The six regions outside A ∩ B ∩ C hold 6k ≤ 1000, so k = 166 and n(A) is at most 166 + 332 + 4 = 502.

``check`` runs through the regions A ∩ B only and A ∩ C only; N is n(U)."""
PARAMS = {'N': 1000}
ANSWER = 502
VARIANTS = [{'N': 700}]


def solve(N=1000):
    k = N // 6
    return 3 * k + N - 6 * k


def check(N=1000):
    best_k, best = 0, 0
    for k in range(1, N // 3 + 1):
        for ab in range(2 * k + 1):
            # A − B = a + ac = k, B − C = b + ab = 2k, C − A = c + bc = 3k
            outside = k + (2 * k - ab) + ab + 3 * k
            if outside <= N:
                size = k + ab + (N - outside)
                best = size if k > best_k else max(best, size)
                best_k = k
    return best
