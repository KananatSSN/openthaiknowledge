"""ข้อ 28 — Backwards: 27 ← 54 ← 108 or 47; 108 ← 216 or 101; 47 ← 94: 216 + 101 + 94 = 411.

``check`` runs the rule forwards for every p; v is the 27."""
PARAMS = {'v': 27}
ANSWER = 411
VARIANTS = [{'v': 30}]


def solve(v=27):
    now = {v}
    for _ in range(3):
        now = {2 * n for n in now} | {n - 7 for n in now if n > 7 and n % 2 == 0}
    return sum(now)


def check(v=27):
    def a(n):
        return n // 2 if n % 2 == 0 else n + 7
    return sum(p for p in range(1, 10 * v + 100) if a(a(a(p))) == v)
