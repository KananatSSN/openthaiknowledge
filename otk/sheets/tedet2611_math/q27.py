"""ข้อ 27 — The table repeats after 6 days, so day 21 is like day 3.

``check`` writes the table down; n is the 21."""
PARAMS = {'n': 21}
ANSWER = 150
VARIANTS = [{'n': 25}]


def solve(n=21):
    return (170, 50, 150, 70, 150, 50)[(n - 1) % 6]


def check(n=21):
    days = ['CDR', 'D', 'DR', 'CD', 'DR', 'D', 'CDR', 'D', 'DR', 'CD', 'DR', 'D', 'CDR', 'D']
    assert all(days[k] == days[k - 6] for k in range(6, 14))
    while len(days) < n:
        days.append(days[-6])
    return sum({'C': 20, 'D': 50, 'R': 100}[ch] for ch in days[n - 1])

