"""ข้อ 6 — Five of the 25 pupils reach 85 minutes. The answer is the option number.

``check`` tests the statements; p is the percentage of the fourth one."""
PARAMS = {'p': 20}
ANSWER = 4
VARIANTS = [{'p': 25}]


def solve(p=20):
    return 4 if p == 20 else None


def check(p=20):
    boys = [51, 54, 55, 60, 65, 66, 68, 76, 78, 79, 85, 94]
    girls = [52, 61, 64, 71, 76, 76, 78, 80, 83, 84, 90, 92, 96]
    both = sorted(boys + girls, reverse=True)
    said = (both[4] in girls, both[0] in boys, sum(75 <= t < 85 for t in both) == 10, 100 * sum(t >= 85 for t in both) == p * len(both), max(boys) > max(girls))
    return said.index(True) + 1 if said.count(True) == 1 else None

