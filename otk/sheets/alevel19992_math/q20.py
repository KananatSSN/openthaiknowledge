"""ข้อ 20 — Aged 21 to 30: 45, 42, 40, 45 and 47, so the mode is the scent of ปีบ.

``check`` lists every customer's choice."""
import statistics

PARAMS = {'young': (10, 19, 15, 11, 14), 'middle': (35, 23, 25, 34, 33)}
ANSWER = 'ปีบ'
VARIANTS = [{'young': (10, 26, 15, 11, 14)}, {'middle': (39, 23, 25, 34, 33)}, {'middle': (35, 23, 40, 34, 33)}]
SCENTS = ('ลีลาวดี', 'จำปี', 'การเวก', 'แก้ว', 'ปีบ')


def solve(young=(10, 19, 15, 11, 14), middle=(35, 23, 25, 34, 33)):
    totals = [a + b for a, b in zip(young, middle)]
    return SCENTS[totals.index(max(totals))]


def check(young=(10, 19, 15, 11, 14), middle=(35, 23, 25, 34, 33)):
    people = [s for group in (young, middle) for s, n in zip(SCENTS, group) for _ in range(n)]
    choice, = statistics.multimode(people)
    return choice
