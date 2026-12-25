"""ข้อ 21 — the mean of x is 46, so set 2 has mean 2·46 + 4 = 96 and variance 2²·10² = 400.

Set 1 is xᵢ + s, set 2 is m xᵢ + s. The answer is (mean, variance). ``check`` builds 20 numbers with the given mean and
spread."""
PARAMS = {'mean': 50, 'sd': 10, 's': 4, 'm': 2}
ANSWER = (96, 400)
VARIANTS = [{'m': 3}, {'s': -5, 'sd': 4}, {'mean': 20, 'm': -1}]


def solve(mean, sd, s, m):
    return m * (mean - s) + s, m * m * sd * sd


def check(mean, sd, s, m):
    first = [mean + sd, mean - sd] * 10
    second = [m * (v - s) + s for v in first]
    avg = sum(second) / 20
    return avg, sum((v - avg) ** 2 for v in second) / 20
