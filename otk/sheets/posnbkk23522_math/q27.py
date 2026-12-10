"""ข้อ 27 — counting grid rectangles in the 7 × 7 board that avoid the five shaded centre cells gives 336.

The answer is the count for an n × n board with the centre plus shaded. ``solve`` tests each rectangle against the five cells;
``check`` uses a prefix-sum table of shaded cells."""

PARAMS = {'n': 7}
ANSWER = 336
VARIANTS = [{'n': 5}, {'n': 9}, {'n': 3}]


def solve(n=7):
    m = n // 2
    shaded = [(m, m), (m - 1, m), (m + 1, m), (m, m - 1), (m, m + 1)]
    cnt = 0
    for r0 in range(n):
        for r1 in range(r0, n):
            for c0 in range(n):
                for c1 in range(c0, n):
                    if not any(r0 <= r <= r1 and c0 <= c <= c1 for r, c in shaded):
                        cnt += 1
    return cnt


def check(n=7):
    m = n // 2
    g = [[0] * (n + 1) for _ in range(n + 1)]
    for r, c in [(m, m), (m - 1, m), (m + 1, m), (m, m - 1), (m, m + 1)]:
        g[r + 1][c + 1] = 1
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            g[i][j] += g[i - 1][j] + g[i][j - 1] - g[i - 1][j - 1]
    cnt = 0
    for top in range(n):
        for bot in range(top + 1, n + 1):
            for left in range(n):
                for right in range(left + 1, n + 1):
                    if g[bot][right] - g[top][right] - g[bot][left] + g[top][left] == 0:
                        cnt += 1
    return cnt
