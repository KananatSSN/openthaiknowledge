"""ข้อ 51 — ∠Q = 90°, QR = 100·sin 30° = 50 and SR = 50·cos 60° = 25 ft.

``check`` puts P and R on an axis and finds the foot of the height."""
import math

PARAMS = {'pr': 100, 'p': 30, 'r': 60}
ANSWER = 25
VARIANTS = [{'pr': 60}, {'p': 40, 'r': 50}, {'pr': 80, 'p': 45, 'r': 70}]


def solve(pr=100, p=30, r=60):
    p, r = math.radians(p), math.radians(r)
    return pr * math.sin(p) / math.sin(p + r) * math.cos(r)


def check(pr=100, p=30, r=60):
    # x·tan p = (pr − x)·tan r for the foot at distance x from P
    tp, tr = math.tan(math.radians(p)), math.tan(math.radians(r))
    return pr - pr * tr / (tp + tr)
