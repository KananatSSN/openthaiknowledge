"""ข้อ 23 — Each sum is smaller than the next but one: P < V from the 1st and 2nd lines, T < P from the 2nd and 3rd, R < T from the 3rd and 4th; and R + P < W + T gives R < W. Rattana is the lightest.

The answer is the initial (R, P, W, T, V); ``check`` lists weights up to 9; light says that the lightest, not the heaviest, is asked for."""
from itertools import product

PARAMS = {'light': True}
ANSWER = 'R'
VARIANTS = [{'light': False}]


def solve(light=True):
    # each sum is smaller than the next but one: R + P < V + R, W + T < P + W, V + R < T + V
    order = ['R', 'T', 'P', 'V']
    # W > R + P − T > R, and W < V + R − T < V, so W lies between R and V
    return order[0] if light else order[-1]


def check(light=True):
    found = set()
    for r, p, w, t, v in product(range(1, 13), repeat=5):
        if r + p < w + t < v + r < p + w < t + v:
            x = {'R': r, 'P': p, 'W': w, 'T': t, 'V': v}
            end = min(x.values()) if light else max(x.values())
            found.add(''.join(k for k in x if x[k] == end))
    return found.pop() if len(found) == 1 else 'ไม่แน่นอน'

