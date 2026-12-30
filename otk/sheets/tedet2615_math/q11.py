"""ข้อ 11 — 2 rectangles, 2 circles, 3 squares and 3 ovals.

``check`` takes the outlines off one by one; n lists the outlines seen of each kind."""
PARAMS = {'n': (2, 2, 3, 3)}
ANSWER = 10
VARIANTS = [{'n': (2, 2, 3, 2)}]


def solve(n=(2, 2, 3, 3)):
    return sum(n)


def check(n=(2, 2, 3, 3)):
    left, count = list(n), 0
    while any(left):
        k = left.index(max(left))
        left[k] -= 1
        count += 1
    return count

