"""ข้อ 2.10 — round n adds (n + 1)(n + 2)/2 boxes (3, 6, 10, …): round 8 adds 45 and round 7 adds 36, 9 more.

The answer is the difference. ``check`` builds the corner stacks."""

PARAMS = {'a': 8, 'b': 7}
ANSWER = 9
VARIANTS = [{'a': 10, 'b': 7}, {'a': 5, 'b': 4}, {'a': 12, 'b': 9}]
NOTE = 'The pattern is read from the figure: the corner stack grows by one layer each round.'


def solve(a=8, b=7):
    t = lambda n: (n + 1) * (n + 2) // 2
    return t(a) - t(b)


def check(a=8, b=7):
    def stack(k):
        return sum(1 for x in range(k) for y in range(k) for z in range(k) if x + y + z < k)
    added = lambda n: stack(n + 1) - stack(n)
    return added(a) - added(b)
