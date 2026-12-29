"""ข้อ 27 — T₁₀ = 3 · C(11, 3) + c · C(11, 2) = 495 + 55c = 5,555, so c = 92.

``check`` adds up the sums for each c."""
PARAMS = {'T': 5555}
ANSWER = 92
VARIANTS = [{'T': 1045}]


def solve(T=5555):
    return (T - 3 * 165) / 55


def check(T=5555):
    for c in range(-200, 200):
        if sum(sum(3 * (k - 1) + c for k in range(1, n + 1)) for n in range(1, 11)) == T:
            return c
    raise ValueError('no solution')
