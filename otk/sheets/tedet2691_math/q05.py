"""ข้อ 5 — The four angles add up to 360°.

``check`` walks round the figure by its outer angles; a lists the given angles."""
PARAMS = {'a': (82, 75, 40)}
ANSWER = 163
VARIANTS = [{'a': (92, 75, 40)}]


def solve(a=(82, 75, 40)):
    return 360 - sum(a)


def check(a=(82, 75, 40)):
    turned = sum(180 - v for v in a)
    return 180 - (360 - turned)

