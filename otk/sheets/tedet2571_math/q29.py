"""ข้อ 29 — Twelve outcomes need ⌈log₂ 12⌉ drops.

``check`` finds the best plan by recursion; n is the number of floors 11."""
PARAMS = {'n': 11}
ANSWER = 4
VARIANTS = [{'n': 20}]


def solve(n=11):
    k = 0
    while 2 ** k < n + 1:
        k += 1
    return k


def check(n=11):
    need = [0]
    for m in range(1, n + 1):                    # m floors still in doubt
        need.append(1 + min(max(need[f - 1], need[m - f]) for f in range(1, m + 1)))
    return need[n]

