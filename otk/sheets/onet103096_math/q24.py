"""ข้อ 24 — Home regions are names, so only the mode fits, and it is the region with most people: ภาคเหนือ.

``check`` lists the people."""
import statistics

NAMES = ('ภาคเหนือ', 'ภาคตะวันออกเฉียงเหนือ', 'ภาคกลาง', 'ภาคตะวันออก', 'ภาคใต้')
PARAMS = {'people': (90, 30, 50, 20, 10)}
ANSWER = 'ฐานนิยม คือ ภาคเหนือ'
VARIANTS = [{'people': (10, 30, 50, 20, 90)}, {'people': (40, 30, 50, 20, 10)}, {'people': (5, 30, 12, 20, 10)}]


def solve(people=(90, 30, 50, 20, 10)):
    return f'ฐานนิยม คือ {NAMES[people.index(max(people))]}'


def check(people=(90, 30, 50, 20, 10)):
    listed = [name for name, n in zip(NAMES, people) for _ in range(n)]
    mode, = statistics.multimode(listed)
    return f'ฐานนิยม คือ {mode}'
