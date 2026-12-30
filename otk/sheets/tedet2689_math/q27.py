"""ข้อ 27 — 405 minutes shown at 45 an hour are 9 hours.

``check`` runs both clocks; s is the time shown."""
PARAMS = {'s': (16, 45)}
ANSWER = 19
VARIANTS = [{'s': (14, 30)}]


def solve(s=(16, 45)):
    shown = 60 * (s[0] - 10) + s[1]
    return 10 + shown // 45


def check(s=(16, 45)):
    slow, right = 10 * 60, 10
    while slow < s[0] * 60 + s[1]:
        slow += 45
        right += 1
    return right if slow == s[0] * 60 + s[1] else None

