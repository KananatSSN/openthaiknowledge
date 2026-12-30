"""ข้อ 16 — g(9) = 85 and f(85) = 683; the other values are 17, 8, −8 and 845.

``check`` evaluates all options; k is the constant 3 in 8x + 3."""
PARAMS = {'k': 3}
ANSWER = 'จ'
VARIANTS = [{'k': 4}]


def solve(k=3):
    # only (f ∘ g)(9) = 8 · 85 + k uses the last branch
    return 'จ' if 8 * 85 + k == 683 else 'ไม่มี'


def check(k=3):
    def f(x):
        return 7 * x * x + x - 8 if x <= 1 else 4 * x + 5 if x <= 7 else 8 * x + k

    def g(x):
        return abs(x) if x <= -3 else 0 if x < 2 else x * x + 4
    good = (f(g(-3)) == 8, g(f(0)) == -8, f(g(-1)) == 8, g(f(6)) == 427, f(g(9)) == 683)
    return ', '.join(n for n, ok in zip('กขคงจ', good) if ok) or 'ไม่มี'
