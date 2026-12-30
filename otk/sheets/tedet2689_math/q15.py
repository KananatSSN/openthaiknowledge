"""ข้อ 15 — 63 = 7 · 9 leaves 3.

``check`` goes through the multiples of 7; r is the remainder."""
PARAMS = {'r': 3}
ANSWER = 63
VARIANTS = [{'r': 0}]


def solve(r=3):
    fit = [n for n in range(37, 96) if n % 7 == 0 and n % 5 == r]
    return fit[0] if len(fit) == 1 else None


def check(r=3):
    left = set(range(5 * 7 + r, 96, 5)) & set(range(42, 96, 7))
    return left.pop() if len(left) == 1 else None

