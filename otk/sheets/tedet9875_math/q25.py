"""ข้อ 25 — 518, 548, …, 968.

``check`` steps by 30 from 8; u is the largest number."""
PARAMS = {'u': 999}
ANSWER = 16
VARIANTS = [{'u': 900}]


def solve(u=999):
    return sum(n % 2 == 0 and (n + 1) % 3 == 0 and (n + 2) % 5 == 0 for n in range(500, u - 1))


def check(u=999):
    return len([n for n in range(8, u - 1, 30) if n >= 500])

