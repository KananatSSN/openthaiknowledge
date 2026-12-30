"""ข้อ 2 — 618340 are left, 154585 in each pond, fewer than 254000. The answer is the option number.

``check`` tests the statements; s is the number sold."""
PARAMS = {'s': 254000}
ANSWER = 4
VARIANTS = [{'s': 244000}]


def solve(s=254000):
    rest = 872340 - s
    if rest == 628340:
        return 3
    return 4 if rest / 4 < s else None


def check(s=254000):
    pond = (872340 - s) / 4
    ok = (872340 - s / 4 == pond, pond == 152085, 4 * pond == 628340, pond < s)
    return next((k for k, w in enumerate(ok, 1) if w), None)

