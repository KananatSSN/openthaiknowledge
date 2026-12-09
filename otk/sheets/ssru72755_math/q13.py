"""ข้อ 2.3 — φ(x) = x mod n (n = 5) from Z onto Z₅ is a homomorphism with kernel 5Z, so Z/5Z ≅ Z₅.

A "show that" item; the answer records (d with Ker φ = dZ, |image|). ``check`` evaluates φ on a range.
"""

from math import gcd

PARAMS = {"n": 5}
ANSWER = (5, 5)
VARIANTS = [{"n": 2}, {"n": 7}, {"n": 12}]
NOTE = "A 'show that' item (first isomorphism theorem); recorded as the kernel and the image size."


def solve(n=5):
    return (n, n)


def check(n=5):
    xs = range(-6 * n, 6 * n + 1)
    g = 0
    for x in xs:
        if x % n == 0:
            g = gcd(g, x)
    return (g, len({x % n for x in xs}))
