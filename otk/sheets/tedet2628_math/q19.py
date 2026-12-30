"""ข้อ 19 — 18 November is a Saturday. The answer is the option number.

``check`` walks back from the last day; d is the 12 days."""
PARAMS = {'d': 12}
ANSWER = 4
VARIANTS = [{'d': 9}]


def solve(d=12):
    # Monday is 0; 3 November is a Friday
    day = (30 - d - 3 + 4) % 7
    return {0: 1, 1: 2, 3: 3, 5: 4, 6: 5}.get(day)


def check(d=12):
    names = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    row = {6 + k: names[k % 7] for k in range(25)}
    return ('Mon', 'Tue', 'Thu', 'Sat', 'Sun').index(row[30 - d]) + 1

