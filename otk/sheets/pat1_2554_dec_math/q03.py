"""ข้อ 3 — n(A) = n(B) + 1, n(A ∩ B) = 3 and n(A ∪ B) = 8, so n(A) + n(B) = 11, n(A) = 6. n(A − B) = 3 and its power set has 8 members.

``ratio`` is the 2, ``inter`` and ``union`` the 8 and 256. ``check`` tries the sizes of the regions."""
from math import log2

PARAMS = {'ratio': 2, 'inter': 8, 'union': 256}
ANSWER = 8
VARIANTS = [{'ratio': 8}, {'union': 1024}, {'inter': 32}]


def solve(ratio, inter, union):
    k, u, d = (round(log2(v)) for v in (inter, union, ratio))
    return 2 ** ((u + k + d) // 2 - k)


def check(ratio, inter, union):
    found = {2 ** a for a in range(12) for b in range(12) for c in range(12)
             if 2 ** (a + c) == ratio * 2 ** (b + c) and 2 ** c == inter and 2 ** (a + b + c) == union}
    return found.pop() if len(found) == 1 else None
