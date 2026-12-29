"""ข้อ 26 — Negative integers go down for ever, so there is no least one: ข is the false statement.

``check`` looks at the extremes of the integers in [−N, N] for N and N + 1: a true extreme stays put."""

PARAMS = {'N': 50}
ANSWER = 'ข'
VARIANTS = [{'N': 10}, {'N': 99}, {'N': 500}]


def solve(N=50):
    # n − 1 is a smaller negative integer than n; n + 1 is a larger natural number than n
    least_natural, least_negative, greatest_natural, greatest_positive = True, -N - 1 >= -N, N + 1 <= N, N + 1 <= N
    truth = {'ก': least_natural, 'ข': least_negative, 'ค': not greatest_natural, 'ง': not greatest_positive}
    return ', '.join(k for k, t in truth.items() if not t)


def check(N=50):
    small, large = range(-N, N + 1), range(-N - 1, N + 2)

    def stays(pick, sign):
        return pick(n for n in small if n * sign > 0) == pick(n for n in large if n * sign > 0)

    truth = {'ก': stays(min, 1), 'ข': stays(min, -1), 'ค': not stays(max, 1), 'ง': not stays(max, 1)}
    return ', '.join(k for k, t in truth.items() if not t)
