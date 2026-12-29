"""ข้อ 6 — With t = 2ˣ, t² − 20t + 64 ≤ 0 gives 4 ≤ t ≤ 16, so [2, 4], which only (1, 5) contains.

The answer is the option that contains the solution set of (4ˣ + c)/(1 + 2ˣ⁺²) ≤ k.
``check`` tests the inequality on a fine grid."""
import math

PARAMS = {'c': 69, 'k': 5}
ANSWER = '(1, 5)'
VARIANTS = [{'c': 80}, {'c': 41}, {'c': 104}]
OPTIONS = {
    '(−∞, 2] ∪ [4, ∞)': lambda x: x <= 2 or x >= 4,
    '(−∞, 3]': lambda x: x <= 3,
    '[3, 16]': lambda x: 3 <= x <= 16,
    '(2, 6)': lambda x: 2 < x < 6,
    '(1, 5)': lambda x: 1 < x < 5,
}


def solve(c=69, k=5):
    s = math.sqrt(4 * k * k - (c - k))           # t² − 4kt + (c − k) ≤ 0
    lo, hi = math.log2(2 * k - s), math.log2(2 * k + s)
    inside = {
        '(−∞, 2] ∪ [4, ∞)': hi <= 2 or lo >= 4,
        '(−∞, 3]': hi <= 3,
        '[3, 16]': lo >= 3 and hi <= 16,
        '(2, 6)': lo > 2 and hi < 6,
        '(1, 5)': lo > 1 and hi < 5,
    }
    return '; '.join(o for o, ok in inside.items() if ok) or 'ไม่มี'


def check(c=69, k=5):
    xs = [i / 256 for i in range(-2560, 2561)]
    sol = [x for x in xs if 4 ** x + c <= k * (1 + 2 ** (x + 2)) + 1e-9]
    return '; '.join(o for o, inside in OPTIONS.items() if all(map(inside, sol))) or 'ไม่มี'
