"""ข้อ 48 — A = 2B and C = 3B ≤ 100, so B is at most 33, in [0, 40].

100 is ``top``. ``check`` tries all pairs."""
PARAMS = {'top': 100}
ANSWER = 33
VARIANTS = [{'top': 50}, {'top': 3}, {'top': 200}]


def solve(top):
    return top // 3


def check(top):
    return max(B for A in range(1, top + 1) for B in range(1, top + 1 - A) if B + (A + B) == 2 * A)
