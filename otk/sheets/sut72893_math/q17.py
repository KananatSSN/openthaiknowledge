"""ข้อ 17 — การแทนค่าที่ทำให้ √(x² − 1) เป็นฟังก์ชันตรีโกณมิติเดียว: x = sec z gives tan z, and x = csc z gives cot z.

The key picks sec z (the usual choice); csc z works the same way. The answer is the tuple of substitutions that
rationalize the root: ("csc", "sec"). ``solve`` uses the identities sec² − 1 = tan², csc² − 1 = cot²;
``check`` tests numerically whether x(z)² − 1 is the square of tan z or cot z on sample angles.
"""

import math

PARAMS = {"a": 1.0}
ANSWER = ("csc", "sec")
VARIANTS = [{"a": 2.0}, {"a": 0.5}, {"a": 3.0}]
NOTE = "The key gives sec z; csc z rationalizes √(x² − 1) just as well (csc²z − 1 = cot²z)."
SUBS = {"sin": math.sin, "cos": math.cos, "csc": lambda z: 1 / math.sin(z), "sec": lambda z: 1 / math.cos(z), "tan": math.tan}
IDENTITY = {"sec": "tan", "csc": "cot"}  # sec² − 1 = tan², csc² − 1 = cot²


def solve(a=1.0):
    """For √(x² − a²), x = a·sub(z)."""
    return tuple(sorted(IDENTITY))


def check(a=1.0):
    zs = (0.3, 0.7, 1.1, 1.4)
    out = []
    for name, sub in SUBS.items():
        vals = [(a * sub(z)) ** 2 - a * a for z in zs]
        if all(abs(v - (a * math.tan(z)) ** 2) < 1e-9 * max(1, v) for v, z in zip(vals, zs)) or \
           all(abs(v - (a / math.tan(z)) ** 2) < 1e-9 * max(1, v) for v, z in zip(vals, zs)):
            out.append(name)
    return tuple(sorted(out))
