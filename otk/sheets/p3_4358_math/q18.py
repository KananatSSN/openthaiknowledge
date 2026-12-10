"""ข้อ 18 — (15 × 20) + (65 × 12) = 300 + 780 = 1,080 baht (option 1). The answer is the value of that number sentence. ``check`` sells the fruit one at a time."""

PARAMS = {'p1': 15, 'n1': 20, 'p2': 65, 'n2': 12}
ANSWER = 1080
VARIANTS = [{'n1': 25}, {'p2': 70}, {'p1': 12, 'n1': 9, 'p2': 30, 'n2': 4}]


def solve(p1=15, n1=20, p2=65, n2=12):
    return p1 * n1 + p2 * n2


def check(p1=15, n1=20, p2=65, n2=12):
    t = 0
    for _ in range(n1):
        t += p1
    for _ in range(n2):
        t += p2
    return t
