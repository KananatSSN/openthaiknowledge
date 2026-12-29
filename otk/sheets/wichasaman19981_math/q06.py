"""ข้อ 6 — D₁ = [−3, 97] and D₂ = (−∞, −1) ∪ (4, ∞), so the intersection is [−3, −1) ∪ (4, 97].

r₁: y = √(t − √(x + s)), r₂: y = 9/√(x² − px − q). The answer is the four end points in order.
``check`` tests every integer (the roots are integers here) and reads off the edges."""
import math

PARAMS = {'s': 3, 't': 10, 'p': 3, 'q': 4}
ANSWER = (-3, -1, 4, 97)
VARIANTS = [{'s': 5}, {'t': 6, 'p': 5, 'q': 6}, {'s': 8, 't': 4, 'p': 1, 'q': 2}]


def solve(s=3, t=10, p=3, q=4):
    d = math.sqrt(p * p + 4 * q)
    return (-s, (p - d) / 2, (p + d) / 2, t * t - s)


def check(s=3, t=10, p=3, q=4):
    dom = [x for x in range(-300, 301)
           if x + s >= 0 and t - math.sqrt(x + s) >= 0 and x * x - p * x - q > 0]
    cut = next(i for i, (a, b) in enumerate(zip(dom, dom[1:])) if b - a > 1)
    return (dom[0], dom[cut] + 1, dom[cut + 1] - 1, dom[-1])   # open edges sit one step out
