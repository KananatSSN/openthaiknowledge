"""ข้อ 18 — L⁻¹{k/(s − a)^{n+1}} (k = 2, a = 3, n = 2; ตัวส่วน s³ − 9s² + 27s − 27) = (k/n!) xⁿ e^{ax} = x²e^{3x}.

The answer is (n, a, k/n!) = (2, 3, 1). ``check`` integrates (D − a)^{n+1} f = 0 with the
impulse-response initial data (f = … = f^{(n−1)} = 0, f^{(n)}(0) = k) by RK4 and fits the
samples to {xʲe^{ax}}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"k": 2.0, "a": 3.0, "n": 2}
ANSWER = (2, 3.0, 1.0)
VARIANTS = [{"a": 1.0}, {"k": 6.0, "n": 3}, {"a": -2.0, "k": 1.0, "n": 1}]
TOL = 1e-7


def solve(k=2.0, a=3.0, n=2):
    return (n, a, k / math.factorial(n))


def check(k=2.0, a=3.0, n=2):
    order = n + 1
    # (D − a)^{order} f = 0  ⇒  f^{(order)} = −Σ_{j<order} C(order, j)(−a)^{order−j} f^{(j)}
    coef = [math.comb(order, j) * (-a) ** (order - j) for j in range(order)]

    def deriv(x, s):
        return [*s[1:], -sum(c * v for c, v in zip(coef, s))]

    start = [0.0] * order
    start[-1] = k
    xs = sample(0.0, 0.5)
    ys = trajectory(deriv, 0.0, start, xs)
    fit = project(xs, ys, [lambda x, j=j: x ** j * math.exp(a * x) for j in range(order)])
    return (n, a, fit[n])
