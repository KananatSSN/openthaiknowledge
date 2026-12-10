"""ข้อ 3 — u a unit of a ring with unity: (1) uv = 1 with v = u⁻¹, (2) u + v = 1 with v = 1 − u, (3) uv = 0 with v = 0, (4) u + v = 0 with
v = −u all hold; (5) u = 1 fails when there are other units.

``solve`` reads off the witnesses; ``check`` searches for v in Z_n for every unit u (n = 10). The answer is the tuple of true options.
"""

from math import gcd

PARAMS = {"n": 10}
ANSWER = (1, 2, 3, 4)
VARIANTS = [{"n": 7}, {"n": 12}, {"n": 2}]
NOTE = ("Options (1)–(4) all hold for a unit (v = u⁻¹, 1 − u, 0 and −u), as the transcriber also noted; the key marks only (1). "
        "Recorded as (1)–(4).")


def solve(n=10):
    units = [u for u in range(1, n) if gcd(u, n) == 1]
    return (1, 2, 3, 4) + ((5,) if units == [1] else ())


def check(n=10):
    units = [u for u in range(n) if any(u * v % n == 1 % n for v in range(n))]
    stmts = {
        1: all(any(u * v % n == 1 for v in range(n)) for u in units),
        2: all(any((u + v) % n == 1 for v in range(n)) for u in units),
        3: all(any(u * v % n == 0 for v in range(n)) for u in units),
        4: all(any((u + v) % n == 0 for v in range(n)) for u in units),
        5: all(u == 1 for u in units),
    }
    return tuple(i for i, v in stmts.items() if v)
