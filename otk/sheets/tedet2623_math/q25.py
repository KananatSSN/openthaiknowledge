"""ข้อ 25 — 8, 17 and 26 have the digit sum 8; the 8th is a Friday.

``check`` walks through the days; s is the digit sum 8."""
PARAMS = {'s': 8}
ANSWER = 26
VARIANTS = [{'s': 10}]


def solve(s=8):
    ok = [d for d in range(1, 32) if d // 10 + d % 10 == s and '1' not in str(d) and d % 7 != 1]
    return ok[0] if len(ok) == 1 else None


def check(s=8):
    day, found = 'Fri', []
    after = {'Fri': 'Sat', 'Sat': 'Sun', 'Sun': 'Mon', 'Mon': 'Tue', 'Tue': 'Wed', 'Wed': 'Thu', 'Thu': 'Fri'}
    for d in range(1, 32):
        if day != 'Fri' and str(d).count('1') == 0 and sum(map(int, str(d))) == s:
            found.append(d)
        day = after[day]
    return found.pop() if len(found) == 1 else None

