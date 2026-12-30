"""ข้อ 29 — AC is 9 m longer than BC and four times as long.

``check`` tries the lengths; s lists both ways."""
PARAMS = {'s': (18, 9)}
ANSWER = 12
VARIANTS = [{'s': (23, 8)}]


def solve(s=(18, 9)):
    return (s[0] - s[1]) // 3 * 4


def check(s=(18, 9)):
    for bc in range(1, s[1]):
        cd = s[1] - bc
        if 4 * bc + cd == s[0]:
            return 4 * bc
    return None

