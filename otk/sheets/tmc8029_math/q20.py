"""ข้อ 20 — Four consecutive numbers have the sum 4n + 6, six 6n + 15 and eight 8n + 28; 666666 leaves 2 when divided by 4, is even and leaves 2
when divided by 8: only statement 1.

``check`` searches the first number; m is the 666666."""
PARAMS = {'m': 666666}
ANSWER = '1'
VARIANTS = [{'m': 666668}]


def solve(m=666666):
    return ', '.join(k for k, n in (('1', 4), ('2', 6), ('3', 8)) if (m - n * (n - 1) // 2) % n == 0) or 'ไม่มี'


def check(m=666666):
    return ', '.join(k for k, n in (('1', 4), ('2', 6), ('3', 8))
                     if any(sum(range(a, a + n)) == m for a in range(m // n - 10, m // n + 10))) or 'ไม่มี'

