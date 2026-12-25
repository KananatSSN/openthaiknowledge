"""ข้อ 26 — with q = p + d and r = p + 2d: p² + pd + 2d² = 46, which has only p = 7, d = −3: 7·4·1 = 28.

``v`` is the 46. The answer lists the products. ``check`` tests the printed equation."""
import math

PARAMS = {'v': 46}
ANSWER = (28,)
VARIANTS = [{'v': 8}, {'v': 11}, {'v': 53}]


def prime(n):
    return n > 1 and all(n % d for d in range(2, math.isqrt(n) + 1))


def solve(v):
    out = set()
    for d in range(-v, v + 1):
        disc = d * d - 4 * (2 * d * d - v)                # p from the quadratic
        if disc >= 0 and math.isqrt(disc) ** 2 == disc:
            for s in (1, -1):
                if (s * math.isqrt(disc) - d) % 2 == 0 and prime((s * math.isqrt(disc) - d) // 2):
                    p = (s * math.isqrt(disc) - d) // 2
                    out.add(p * (p + d) * (p + 2 * d))
    return tuple(sorted(out))


def check(v):
    return tuple(sorted({p * q * (2 * q - p) for p in range(2, 200) if prime(p) for q in range(-200, 400)
                         if p * p + q * (2 * q - p) == p * (2 * q - p) + v}))
