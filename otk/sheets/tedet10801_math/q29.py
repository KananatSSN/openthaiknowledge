"""ข้อ 29 — 14, 22, 27, 39, 41, 72, 89, 93 and 98.

``check`` goes back from the result; r is the result."""
PARAMS = {'r': 4}
ANSWER = 9
VARIANTS = [{'r': 5}]


def solve(r=4):
    count = 0
    for n in range(10, 100):
        while n > 9:
            n = (n // 10) * (n % 10)
        count += n == r
    return count


def check(r=4):
    found, new = set(), {r}
    while new:
        new = {10 * a + b for a in range(1, 10) for b in range(10) if a * b in new} - found
        found |= new
    return len(found)

