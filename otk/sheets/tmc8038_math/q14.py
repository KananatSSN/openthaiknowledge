"""ข้อ 14 — (n²⁵⁵⁴ + 1)(n²⁵⁵⁶ + 1) − (n²⁵⁵⁵ + 1)² = n²⁵⁵⁴(n − 1)² > 0, so A > B.

``check`` multiplies crosswise with whole numbers; e is the 2554 and plus the 1 added everywhere."""
PARAMS = {'e': 2554, 'plus': 1}
ANSWER = 'A > B'
VARIANTS = [{'e': 2554, 'plus': -1}]


def solve(e=2554, plus=1):
    # the difference is plus · n^e · (n − 1)²
    return 'A > B' if plus > 0 else 'A = B' if plus == 0 else 'A < B'


def check(e=2554, plus=1):
    p = 2555 ** e
    left, right = (p + plus) * (p * 2555 ** 2 + plus), (p * 2555 + plus) ** 2
    return 'A > B' if left > right else 'A = B' if left == right else 'A < B'

