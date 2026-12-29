"""ข้อ 15 — A ∩ C = (−π/2, π/2); outside it, [0, π] keeps [π/2, π].

``check`` tests membership at multiples of π/8."""
PARAMS = {'outside': True}                      # (A ∩ C)′ ∩ B, or (A ∩ C) ∩ B
ANSWER = '1'
VARIANTS = [{'outside': False}]


def solve(outside=True):
    return '1' if outside else '2'


def check(outside=True):
    opts = (lambda k: 4 <= k <= 8, lambda k: 0 <= k < 4, lambda k: -4 < k <= 0, lambda k: -4 < k < 4)

    def inside(k):                              # the angle kπ/8
        both = -4 <= k <= 4 and -4 < k < 4
        return both != outside and 0 <= k <= 8
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if all(inside(k) == o(k) for k in range(-16, 17)))
