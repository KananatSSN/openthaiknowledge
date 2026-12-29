"""ข้อ 31 — g′(1) = (2 − 4)/4 and g′(0) = −2, so the integral is 3/2.

``check`` takes small quotients of g with a straight f at each end."""
PARAMS = {'one': (1, 1), 'zero': (-2, -2)}      # (f, f′) at 1 and at 0
ANSWER = 1.5
TOL = 1e-6
VARIANTS = [{'one': (1, 3)}, {'zero': (-2, 1)}]


def solve(one=(1, 1), zero=(-2, -2)):
    return (2 * one[1] - 4 * one[0]) / 4 - zero[1]


def check(one=(1, 1), zero=(-2, -2)):
    def slope(at, value, d, h=1e-5):
        return ((value + d * h) / ((at + h) ** 4 + 1) - (value - d * h) / ((at - h) ** 4 + 1)) / (2 * h)
    return slope(1, *one) - slope(0, *zero)
