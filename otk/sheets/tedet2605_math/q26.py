"""ข้อ 26 — (x + 3y − 2)(x − 2y + 5).

``check`` searches the integers; m is the 19."""
PARAMS = {'m': 19}
ANSWER = 4
VARIANTS = [{'m': 16}]


def solve(m=19):
    # a, c = 3, -2; b + d = 3; 3d - 2b = m; the constant follows
    d = (m + 6) // 5
    return 3 - 2 + 3 if 3 * d - 2 * (3 - d) == m and (3 - d) * d == -10 else None


def check(m=19):
    for a in range(-6, 7):
        c = 1 - a
        if a * c != -6:
            continue
        for b in range(-10, 11):
            d = 3 - b
            if b * d == -10 and a * d + b * c == m:
                return a + b + c + d
    return None

