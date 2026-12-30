"""ข้อ 14 — Steps of 100.

``check`` fills the gap between its neighbours; s is the first number."""
PARAMS = {'s': 129}
ANSWER = 629
VARIANTS = [{'s': 104}]


def solve(s=129):
    return s + 5 * 100


def check(s=129):
    return ((s + 400) + (s + 600)) // 2

