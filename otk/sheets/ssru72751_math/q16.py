"""ข้อ 6.2 — Z₉₉ × Z₁₀₀ ≅ Z₉₉₀₀ (gcd 1), 9900 = 2²3²5²11: τ = 3·3·3·2 = 54 subgroups.

The answer is the count. ``check`` finds every element order (component orders by iteration, combined by lcm) and counts the
distinct ones — a cyclic group has exactly one subgroup per order.
"""

from math import lcm

PARAMS = {"m": 99, "n": 100}
ANSWER = 54
VARIANTS = [{"m": 4, "n": 9}, {"m": 8, "n": 15}, {"m": 25, "n": 49}]


def solve(m=99, n=100):
    N = m * n
    return sum(1 for d in range(1, N + 1) if N % d == 0)


def check(m=99, n=100):
    def orders(k):
        out = []
        for x in range(k):
            o, s = 1, x % k
            while s:
                s, o = (s + x) % k, o + 1
            out.append(o)
        return set(out)

    return len({lcm(a, b) for a in orders(m) for b in orders(n)})
