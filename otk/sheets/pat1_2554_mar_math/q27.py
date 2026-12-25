"""ข้อ 27 — n(P(A)) = 4, n(P(B)) = 16, n(P(A ∪ B)) = 32: 2, 4 and 5 members, so A ∩ B has 1 and n(P(A) ∪ P(B)) = 4 + 16 − 2 = 18.

``x``, ``y`` and ``z`` are the 4, 256 and 32 in the logarithms. ``check`` evaluates the printed powers and builds the sets."""
import math
from itertools import combinations

PARAMS = {'x': 4, 'y': 256, 'z': 32}
ANSWER = 18
VARIANTS = [{'z': 64}, {'z': 16}, {'y': 64}]


def solve(x, y, z):
    pa, pb = 2 * (x.bit_length() - 1), math.isqrt(y)
    return pa + pb - pa * pb // z                         # 2^(a + b − u)


def check(x, y, z):
    sizes = (math.log(x) / math.log(math.sqrt(2)), math.sqrt(5) ** math.log(y, 5), 3 ** (2 * math.log(z, 9)))
    a, b, u = (round(math.log2(s)) for s in sizes)
    power = lambda s: {frozenset(c) for k in range(len(s) + 1) for c in combinations(s, k)}
    return len(power(range(a)) | power(range(u - b, u)))
