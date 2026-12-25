"""ข้อ 14 — (z² + 1)(z² + iz − 1) = 0: the other roots (±√3 − i)/2 have size 1, but z − 1/z = −i. (1) is true and (2) false.

``k`` = 1 multiplies z³ + z. The answer is ((1), (2)). ``check`` finds the four roots together."""
PARAMS = {'k': 1}
ANSWER = (True, False)
VARIANTS = [{'k': -1}, {'k': 3}, {'k': 0.5}]


def solve(k):
    return abs(k) <= 2, k == -1


def check(k):
    f = lambda z: z ** 4 + 1j * k * (z ** 3 + z) - 1      # the equation divided by i
    Z = [complex(0.4, 0.9) ** j for j in range(4)]
    for _ in range(300):
        for i in range(4):
            d = 1
            for j in range(4):
                if j != i:
                    d *= Z[i] - Z[j]
            Z[i] -= f(Z[i]) / d
    assert max(abs(f(z)) for z in Z) < 1e-9
    return all(abs(abs(z) - 1) < 1e-6 for z in Z), all(abs(z - 1 / z - 1j) < 1e-6 for z in Z if abs(z * z + 1) > 1e-6)
