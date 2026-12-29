"""ข้อ 8 — A = [−1/2, 11/2) and B = (−4, 5), so A ∪ B = (−4, 11/2) and −3 + … + 5 = 9.

``check`` tests whole numbers in the inequalities as printed."""
PARAMS = {'left': -2, 'p': 4, 'q': 5}
ANSWER = 9
VARIANTS = [{'left': -4}, {'p': 6, 'q': 2}]


def solve(left=-2, p=4, q=5):
    # A: −1/2 ≤ x < (3 − 4·left)/2; B: −p < x < q
    A = {x for x in range(-60, 61) if -1 <= 2 * x < 3 - 4 * left}
    return sum(A | set(range(-p + 1, q)))


def check(left=-2, p=4, q=5):
    return sum(x for x in range(-60, 61)
               if left < (3 - 2 * x) / 4 <= 1 or (x != q and (x + p) / (x - q) < 0))
