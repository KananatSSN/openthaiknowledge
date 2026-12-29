"""ข้อ 13 — The graph is f(x) = |x + 2| − 2: f(−11) = 7, f(−3) = −1, f(3) = 3, so 77 + 9 = 86.

``check`` walks along the arms from the lowest point one square at a time."""
PARAMS = {'h': -2, 'k': -2, 'far': -11}
ANSWER = 86
VARIANTS = [{'far': -10}, {'k': -3}]


def solve(h=-2, k=-2, far=-11):
    def f(x):
        return abs(x - h) + k
    return -far * f(far) - 3 * f(-3) * f(3)


def check(h=-2, k=-2, far=-11):
    height = {h: k}
    for step in range(1, 20):
        height[h + step] = height[h + step - 1] + 1
        height[h - step] = height[h - step + 1] + 1
    return -far * height[far] - 3 * height[-3] * height[3]
