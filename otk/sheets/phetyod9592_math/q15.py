"""ข้อ 15 — Twenty base-3 digits pair off into base-9 digits; the first pair is (12)₃ = 5.

``check`` converts the number."""
PARAMS = {'digits': '12112211122211112222'}
ANSWER = 5
VARIANTS = [{'digits': '2112211122211112222'}]


def solve(digits='12112211122211112222'):
    return int(digits[:2 - len(digits) % 2], 3)


def check(digits='12112211122211112222'):
    x = int(digits, 3)
    while x >= 9:
        x //= 9
    return x
