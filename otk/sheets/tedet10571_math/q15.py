"""ข้อ 15 — (a + 1)²(b + 2) = 11² · 13, so a/b = 10/11 = 0.909090….

``check`` searches the numbers; p is the last place."""
PARAMS = {'p': 11}
ANSWER = 27
VARIANTS = [{'p': 13}]


def solve(p=11):
    return 9 * sum(k % 2 for k in range(6, p + 1))


def check(p=11):
    out = set()
    for a in range(1, 60):
        for b in range(1, 1600):
            if a * a * b + 2 * a * b + 2 * a * a + 4 * a + b + 2 == 1573:
                out.add(sum(int(d) for d in str(10 ** p * a // b).zfill(p)[5:p]))
    return out.pop() if len(out) == 1 else None

