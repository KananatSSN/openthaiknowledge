"""ข้อ 10 — 12.43 and 1.243. The answer is the option number.

``check`` tests the options in grams."""
PARAMS = {'o': [10243, 11187, 12554, 13673, 14785]}
ANSWER = 4
VARIANTS = [{'o': [11187, 12554, 13673, 14785, 10243]}]


def solve(o=[10243, 11187, 12554, 13673, 14785]):
    return o.index(12430 * 11 // 10) + 1


def check(o=[10243, 11187, 12554, 13673, 14785]):
    return next(k for k, g in enumerate(o, 1) if 10 * (g - 12430) == 12430)

