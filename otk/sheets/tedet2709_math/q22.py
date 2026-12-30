"""ข้อ 22 — Each weighing leaves one of three heaps: 26, 9, 3, 1.

``check`` finds the best split for every number; n is the number of coins."""
PARAMS = {'n': 26}
ANSWER = 3
VARIANTS = [{'n': 30}]


def solve(n=26):
    k = 0
    while 3 ** k < n:
        k += 1
    return k


def check(n=26):
    need = [0, 0]
    for m in range(2, n + 1):
        need.append(1 + min(max(need[x], need[m - 2 * x]) for x in range(1, m // 2 + 1)))
    return need[n]

