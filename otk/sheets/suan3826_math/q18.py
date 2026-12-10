"""ข้อ 18 — sums of 5, 4 and 3 consecutive numbers are multiples of 5, numbers 2 more than a multiple of 4, and multiples of 3:
the first above 330 is 390, and the cube's surface is 6 × 390² = 912,600.

The answer is the surface area. ``check`` searches sums of runs directly."""

PARAMS = {'floor': 330, 'runs': (5, 4, 3)}
ANSWER = 912600
VARIANTS = [{'floor': 400}, {'runs': (4, 3)}, {'floor': 100, 'runs': (5, 3)}]


def solve(floor=330, runs=(5, 4, 3)):
    def ok(x, k):
        rest = x - k * (k - 1) // 2
        return rest >= k and rest % k == 0
    x = floor + 1
    while not all(ok(x, k) for k in runs):
        x += 1
    return 6 * x * x


def check(floor=330, runs=(5, 4, 3)):
    sums = [{sum(range(s, s + k)) for s in range(1, 10 ** 4)} for k in runs]
    x = min(set.intersection(*sums) - set(range(floor + 1)))
    return 6 * x * x
