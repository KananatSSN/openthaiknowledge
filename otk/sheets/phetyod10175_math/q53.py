"""ข้อ 53 — (k² + k + 1)/k! = (k + 1)/k! + k/(k − 1)! telescopes to −1 + 2549/2548!, so a + b + c = 5096.

``check`` adds the whole series exactly, over the denominator n!."""
PARAMS = {'n': 2548}
ANSWER = 5096
VARIANTS = [{'n': 10}]


def solve(n=2548):
    return -1 + (n + 1) + n


def check(n=2548):
    top, whole = 0, 1
    for k in range(1, n + 1):
        top = top * k + (-1) ** k * (k * k + k + 1)
        whole *= k
    # top/n! = a + b/n! with 0 < b < n!
    a, b = divmod(top, whole)
    return a + b + n
