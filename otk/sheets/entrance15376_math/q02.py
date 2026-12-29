"""ข้อ 2 — apply the rule twice to each number: x² up to 9, otherwise the units digit of x².

``check`` tables f and looks the values up."""
PARAMS = {'xs': (3, 5, 8)}
ANSWER = 12
VARIANTS = [{'xs': (2, 4, 7)}, {'xs': (1, 6, 9)}]


def solve(xs=(3, 5, 8)):
    def f(x):
        return x * x if x * x <= 9 else x * x % 10
    return sum(f(f(x)) for x in xs)


def check(xs=(3, 5, 8)):
    table = {x: int(str(x * x)[-1]) for x in range(1, 10)}      # one-digit squares are their own last digit
    return sum(table[table[x]] for x in xs)
