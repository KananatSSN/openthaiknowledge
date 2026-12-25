"""ข้อ 30 — (a − 2)² + (b + 1)² = 0, so a = 2 and b = −1. ก is wrong; 2a − b = 5 = a + 3b², so ข is right.

The condition is a² + b² + K = 2(Aa + Bb + C). ``check`` tries whole numbers and several n."""
PARAMS = {'A': 2, 'B': -1, 'C': 2, 'K': 9}
ANSWER = 'ข'
VARIANTS = [{'A': 1, 'B': 3, 'C': 0, 'K': 10}, {'A': 3, 'B': 1, 'C': 0, 'K': 10}, {'A': 4, 'B': 1, 'C': 0, 'K': 17}]


def solve(A, B, C, K):
    assert A * A + B * B + 2 * C == K                    # (a − A)² + (b − B)² = 0
    return ('ก' if A < B else '') + ('ข' if 2 * A - B == A + 3 * B * B else '') or 'ไม่มี'


def check(A, B, C, K):
    fits = [(a, b) for a in range(-30, 31) for b in range(-30, 31) if a * a + b * b + K == 2 * (A * a + B * b + C)]
    first = all(a < b for a, b in fits)
    second = all((2 * a - b) ** n == (a + 3 * b * b) ** n for a, b in fits for n in range(1, 8))
    return ('ก' if first else '') + ('ข' if second else '') or 'ไม่มี'
