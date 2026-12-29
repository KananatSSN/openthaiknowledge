"""ข้อ 6 — 4³ = 64 < 99 < 125, so ข is right; 2 is the least prime, 10 has four divisors, and 1 × 2 = 2.

``cube`` is the number under the cube root; ข still claims 4. ``check`` counts instead of using facts."""

PARAMS = {'cube': 99}
ANSWER = 'ข'
VARIANTS = [{'cube': 70}, {'cube': 124}, {'cube': 126}]


def solve(cube=99):
    return 'ข' if 4 ** 3 < cube <= 5 ** 3 else 'ไม่มี'


def check(cube=99):
    def divisors(n):
        return [d for d in range(1, n + 1) if n % d == 0]

    truth = {
        'ก': min(n for n in range(2, 30) if len(divisors(n)) == 2) == 3,
        'ข': max(n for n in range(1, 50) if n * n * n < cube) == 4,
        'ค': len(divisors(10)) == 3,
        'ง': min(n * (n + 1) for n in range(1, 20)) == 6,
    }
    return ', '.join(k for k, t in truth.items() if t) or 'ไม่มี'
