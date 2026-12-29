"""ข้อ 20 — aₙ = 2ⁿ⁺¹/(4n + 1), so a₈ = 512/33.

``check`` doubles the top and adds 4 below."""
PARAMS = {'n': 8}
ANSWER = '512/33'
VARIANTS = [{'n': 6}]


def solve(n=8):
    return f'{2 ** (n + 1)}/{4 * n + 1}'


def check(n=8):
    top, below = 4, 5
    for _ in range(n - 1):
        top, below = 2 * top, below + 4
    return f'{top}/{below}'
