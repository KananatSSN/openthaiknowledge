"""ข้อ 2 — (3^x + 3^(−x))² = 3^(2x) + 2 + 3^(−2x), so the value is k² − 2.

``check`` finds the constant for several x; s is the sign between the two powers in k."""
PARAMS = {'s': 1}
ANSWER = 'k² − 2'
VARIANTS = [{'s': -1}]


def solve(s=1):
    return 'k² − 2' if s > 0 else 'k² + 2'


def check(s=1):
    gaps = set()
    for x in (0, 0.5, 1, -0.7):
        k = 3 ** x + s * 3 ** -x
        gaps.add(round(9 ** x + 9 ** -x - k * k, 9))
    assert len(gaps) == 1
    return f"k² {'+' if min(gaps) > 0 else '−'} {abs(round(gaps.pop()))}"
