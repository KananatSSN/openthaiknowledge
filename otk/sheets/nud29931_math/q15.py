"""ข้อ 15 — 800 guests, 40% not students (320); students 480, of whom 25% are P.6 (120), 60% of them boys (72): 72/320 = 22.5% (option 3).

The answer is the percentage. ``check`` counts people.
"""

PARAMS = {"n": 800, "non": 40, "p6": 25, "girls": 40}
ANSWER = 22.5
VARIANTS = [{"girls": 50}, {"non": 50}, {"n": 1000, "p6": 20}]
TOL = 1e-9


def solve(n=800, non=40, p6=25, girls=40):
    return (1 - non / 100) * p6 / 100 * (1 - girls / 100) / (non / 100) * 100


def check(n=800, non=40, p6=25, girls=40):
    others = n * non // 100
    students = n - others
    grade6 = students * p6 // 100
    boys = grade6 - grade6 * girls // 100
    return boys * 100 / others
