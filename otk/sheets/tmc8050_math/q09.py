"""ข้อ 9 — The degrees add up to 38 ≥ 3v, so v = 12 at most, with 2 left over: at most two vertices of degree 4.

``check`` tests degree lists with the Erdős–Gallai condition; e is the number of edges."""
PARAMS = {'e': 19}
ANSWER = 2
VARIANTS = [{'e': 20}]


def solve(e=19):
    return 2 * e % 3


def check(e=19):
    def drawable(d):
        return sum(d) % 2 == 0 and all(sum(d[:k]) <= k * (k - 1) + sum(min(v, k) for v in d[k:]) for k in range(1, len(d) + 1))
    for v in range(2 * e, 0, -1):
        best = None
        for fours in range(v + 1):
            left = 2 * e - 4 * fours - 3 * (v - fours)
            # what is left goes to one vertex of degree 5 or more, or there is nothing left
            if left == 0 and drawable([4] * fours + [3] * (v - fours)):
                best = fours
            elif left >= 2 and fours < v and drawable([3 + left] + [4] * fours + [3] * (v - fours - 1)):
                best = fours
        if best is not None:
            return best
    raise ValueError('no graph')
