"""ข้อ 22 — 3w + d = 33 with w + d ≤ 14 and d ≥ 1 leaves w = 10 and d = 3.

``check`` lists all numbers of wins, draws and defeats; s is the 33."""
PARAMS = {'s': 33}
ANSWER = 3
VARIANTS = [{'s': 40}]


def solve(s=33):
    found = {s - 3 * a for a in range(1, 15) if s - 3 * a >= 1 and 15 - a - (s - 3 * a) >= 1}
    return found.pop() if len(found) == 1 else 'มากกว่าหนึ่งค่า'


def check(s=33):
    found = {b for z in range(1, 16) for a in range(1, 16) for b in range(1, 16) if a + b + z == 15 and 3 * a + b == s}
    return max(found) if len(found) == 1 else 'มากกว่าหนึ่งค่า'

