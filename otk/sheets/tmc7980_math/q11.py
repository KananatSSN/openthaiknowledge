"""ข้อ 11 — Each further blue point needs four places: ⌊2018/4⌋ + 1 = 505.

``check`` fills the points by dynamic programming; n is the 2019."""
PARAMS = {'n': 2019}
ANSWER = 505
VARIANTS = [{'n': 1000}]


def solve(n=2019):
    return (n - 1) // 4 + 1


def check(n=2019):
    # best[i]: most blue points up to i when i is blue
    best, reach = [1] + [0] * (n - 1), 0
    for i in range(4, n):
        reach = max(reach, best[i - 4])
        best[i] = reach + 1
    return best[-1]
