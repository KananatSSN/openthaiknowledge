"""ข้อ 6 — 35 times 495. The answer is the option number.

``check`` computes the products; f lists the other factors."""
PARAMS = {'f': ((4, 8), (3, 11), (7, 5), (6, 5), (8, 4))}
ANSWER = 3
VARIANTS = [{'f': ((4, 8), (3, 11), (7, 5), (6, 6), (8, 4))}]


def solve(f=((4, 8), (3, 11), (7, 5), (6, 5), (8, 4))):
    v = [a * b for a, b in f]
    return v.index(max(v)) + 1


def check(f=((4, 8), (3, 11), (7, 5), (6, 5), (8, 4))):
    products = {k: 495 * a * b for k, (a, b) in enumerate(f, 1)}
    return max(products, key=products.get)

