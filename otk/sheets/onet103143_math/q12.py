"""ข้อ 12 — D_f = (−∞, 3] and R_g = [−2, ∞) together cover every real number.

``end`` is the 3 under the root and ``low`` the least value of g. The answer is the union as intervals.
``check`` tests points on a grid."""
PARAMS = {'end': 3, 'low': -2}
ANSWER = '(-∞, ∞)'
VARIANTS = [{'end': -5}, {'end': -2}]


def solve(end=3, low=-2):
    return '(-∞, ∞)' if low <= end else f'(-∞, {end}] ∪ [{low}, ∞)'


def check(end=3, low=-2):
    def inside(x):
        return end - x >= 0 or x - low >= 0      # x ∈ D_f, or |t| = x − low has a solution
    gaps = [k / 4 for k in range(-80, 81) if not inside(k / 4)]
    return '(-∞, ∞)' if not gaps else f'(-∞, {round(min(gaps) - 0.25)}] ∪ [{round(max(gaps) + 0.25)}, ∞)'
