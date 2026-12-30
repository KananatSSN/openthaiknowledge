"""ข้อ 9 — 333 = 110 + 111 + 112 and 55555 = 11109 + … + 11113, but four consecutive numbers have the sum 4n + 6, never 4444.

``check`` searches the first number; m is the second sum."""
PARAMS = {'m': 4444}
ANSWER = '1, 3'
VARIANTS = [{'m': 4442}]


def solve(m=4444):
    return ', '.join(k for k, s, n in (('1', 333, 3), ('2', m, 4), ('3', 55555, 5)) if (s - n * (n - 1) // 2) % n == 0) or 'ไม่มี'


def check(m=4444):
    return ', '.join(k for k, s, n in (('1', 333, 3), ('2', m, 4), ('3', 55555, 5))
                     if any(sum(range(a, a + n)) == s for a in range(-100, 12000))) or 'ไม่มี'
