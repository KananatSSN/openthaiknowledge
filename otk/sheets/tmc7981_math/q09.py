"""ข้อ 9 — X = Z = {4583} and Y = {4583, −543}: X = Z ⊂ Y.

``check`` tests whole numbers in all three equations; s is the number on the right side of the third."""
PARAMS = {'s': 2563}
ANSWER = 'X = Z ⊂ Y'
VARIANTS = [{'s': -2563}]


def solve(s=2563):
    # for −2563 the set Z = {−543} is another part of Y
    return 'X = Z ⊂ Y' if s > 0 else 'ไม่มี'


def check(s=2563):
    R = range(-6000, 6001)
    X = {x for x in R if x - 2020 >= 0 and x - 2020 == 2563}
    Y = {x for x in R if (x - 2020) ** 2 == 2563 ** 2}
    Z = {x for x in R if x - 2020 == s}
    options = {'X = Z ⊂ Y': X == Z < Y, 'X = Y ⊂ Z': X == Y < Z, 'Y = Z ⊂ X': Y == Z < X, 'X = Z = Y': X == Z == Y}
    return ', '.join(k for k, ok in options.items() if ok) or 'ไม่มี'
