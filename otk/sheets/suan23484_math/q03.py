"""ข้อ 3 — c = 15 × 3 + 11 = 56, b = 2c + 8 = 120 and a = b + 4 = 124; ห.ร.ม.(124, 120, 56) = 4.

The answer is the ห.ร.ม. ``check`` searches a, b, c."""

PARAMS = {'q1': (1, 4), 'q2': (2, 8), 'q3': (15, 3, 11)}
ANSWER = 4
VARIANTS = [{'q1': (1, 6)}, {'q2': (3, 9)}, {'q3': (15, 4, 11)}]
NOTE = 'Variants keep the remainders below the divisors.'


def solve(q1=(1, 4), q2=(2, 8), q3=(15, 3, 11)):
    import math
    c = q3[0] * q3[1] + q3[2]
    b = q2[0] * c + q2[1]
    a = q1[0] * b + q1[1]
    return math.gcd(a, b, c)


def check(q1=(1, 4), q2=(2, 8), q3=(15, 3, 11)):
    for c in range(31, 1000):
        if c // q3[0] == q3[1] and c % q3[0] == q3[2]:
            for b in range(c, 10 ** 4):
                if b // c == q2[0] and b % c == q2[1]:
                    a = b * q1[0] + q1[1]
                    return max(d for d in range(1, c + 1) if a % d == 0 and b % d == 0 and c % d == 0)
    return None
