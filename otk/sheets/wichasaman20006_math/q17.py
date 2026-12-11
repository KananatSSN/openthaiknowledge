"""ข้อ 17 — the left side is 2^(3x + 3) = 8·8ˣ and the right is 4ˣ(1 + 4 + 16) = 21·4ˣ, so 2ˣ = 21/8 and
x = log₂(21/8).

Shifts (s₁, s₂, s₃) on both sides: 2^(x+s₁)·2^(x+s₂)·2^(x+s₃) = Σ 4^(x+sᵢ). ``check`` bisects the difference of the
logarithms of the two sides."""
import math

PARAMS = {'shifts': (0, 1, 2)}
ANSWER = math.log2(21 / 8)
TOL = 1e-9
VARIANTS = [{'shifts': (0, 1, 3)}, {'shifts': (1, 2, 3)}, {'shifts': (0, 0, 1)}]


def solve(shifts=(0, 1, 2)):
    S = sum(shifts)
    R = sum(4 ** s for s in shifts)
    n = len(shifts)
    return math.log2(R / 2 ** S) / (n - 2)


def check(shifts=(0, 1, 2)):
    g = lambda x: sum(x + s for s in shifts) * math.log(2) - math.log(sum(4 ** (x + s) for s in shifts))
    lo, hi = -50.0, 50.0
    assert g(lo) * g(hi) < 0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if g(lo) * g(mid) <= 0 else (mid, hi)
    return (lo + hi) / 2
