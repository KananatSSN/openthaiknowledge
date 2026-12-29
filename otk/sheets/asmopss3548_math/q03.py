"""ข้อ 3 — y = 1 gives f(x) = f(x − 1) + 3(x + 1), so f(21) = 3 + 3(3 + 4 + … + 22) = 753. The rule contradicts itself for other y (f(0) comes out as 0 and as −3), so this is the intended way.

``solve`` has the closed form; ``check`` steps upwards."""
PARAMS = {'n': 21}
ANSWER = 753
VARIANTS = [{'n': 11}]


def solve(n=21):
    return 3 * (n + 1) * (n + 2) // 2 - 6


def check(n=21):
    f = 3
    for x in range(2, n + 1):
        f += (x + 1) * 3
    return f
