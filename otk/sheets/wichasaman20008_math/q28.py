"""ข้อ 28 — near 0, |x + 1| = x + 1 is smooth, so x|x + 1|, x/|x + 1| and x²|x + 1| are differentiable, and so is
x|x| (derivative 0). But |x|(x + 1) behaves like |x| there (one-sided slopes −1 and 1): statement 3 is the false one.

The functions are x|x + s|, x/|x + s|, |x|(x + s), x²|x + s|, x|x|; the answer is the number of the false statement.
``check`` compares one-sided difference quotients at 0."""

PARAMS = {'s': 1}
ANSWER = 3
VARIANTS = [{'s': 0}, {'s': 2}, {'s': -1}]


def solve(s=1):
    false = []
    if s == 0:
        false.append(2)            # x/|x| is undefined at 0
    if s != 0:
        false.append(3)            # |x|·(x + s) with x + s ≠ 0 at 0
    return false[0] if len(false) == 1 else None


def check(s=1):
    fs = [lambda x: x * abs(x + s), lambda x: x / abs(x + s), lambda x: abs(x) * (x + s),
          lambda x: x * x * abs(x + s), lambda x: x * abs(x)]
    false = []
    for i, f in enumerate(fs, 1):
        try:
            f0 = f(0)
            h = 1e-7
            right, left = (f(h) - f0) / h, (f0 - f(-h)) / h
            if abs(right - left) > 1e-4:
                false.append(i)
        except ZeroDivisionError:
            false.append(i)
    return false[0] if len(false) == 1 else None
