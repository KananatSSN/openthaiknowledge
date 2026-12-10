"""ข้อ 17 — 300 correct answers among 100 students who each get at most 3 right forces exactly 3 each; so each misses one question,
40, 30, 20 and 10 students missing questions 1–4, and those right on both 1 and 2 are the 30 who missed 3 or 4.

The answer is the count. ``check`` builds the students and counts directly."""

PARAMS = {'N': 100, 'right': (60, 70, 80, 90)}
ANSWER = 30
VARIANTS = [{'right': (50, 70, 90, 90)}, {'right': (75, 75, 75, 75)}, {'N': 50, 'right': (20, 30, 50, 50)}]


def solve(N=100, right=(60, 70, 80, 90)):
    miss = [N - r for r in right]
    assert sum(right) == 3 * N
    return miss[2] + miss[3]


def check(N=100, right=(60, 70, 80, 90)):
    assert sum(right) == 3 * N
    students = []
    for q, r in enumerate(right):
        students += [q] * (N - r)              # the question each student misses
    return sum(1 for m in students if m not in (0, 1))
