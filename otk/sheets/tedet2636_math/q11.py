"""ข้อ 11 — One number goes down and the other goes up, so every sum is 42.

``check`` writes the lines down to the sixth; a is the 27."""
PARAMS = {'a': 27}
ANSWER = 42
VARIANTS = [{'a': 31}]


def solve(a=27):
    return a + 15


def check(a=27):
    x, y = a, 15
    for _ in range(5):
        x, y = x - 1, y + 1
    return x + y

