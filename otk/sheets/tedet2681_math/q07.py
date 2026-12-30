"""ข้อ 7 — 576 minutes shown at 48 an hour are 12 hours.

``check`` runs both clocks; t is the time shown."""
PARAMS = {'t': (18, 36)}
ANSWER = 21
VARIANTS = [{'t': (17, 0)}]


def solve(t=(18, 36)):
    return 9 + ((t[0] - 9) * 60 + t[1]) // (60 - 12)


def check(t=(18, 36)):
    slow, right = 9 * 60, 9
    while slow < 60 * t[0] + t[1]:
        slow += 48
        right += 1
    return right if slow == 60 * t[0] + t[1] else None

