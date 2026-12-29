"""ข้อ 11 — the false statement is number 3: 6 | 2 · 3 but 6 divides neither 2 nor 3.

``prime`` adds the condition that a is prime, which makes it true. The answer lists the false statements.
``check`` tries small numbers. Statement 2 follows the scan of the original (ค.ร.น.); the retyped copy misprints it."""
from math import gcd, lcm

PARAMS = {'prime': False}
ANSWER = '3'
VARIANTS = [{'prime': True}]


def solve(prime=False):
    return 'ไม่มี' if prime else '3'


def check(prime=False):
    R, false = range(1, 25), set()
    for x in R:
        for y in R:
            for z in R:
                if y % x == 0 == z % x and gcd(y, z) % x:
                    false.add(1)
                if z % x == 0 == z % y and z % lcm(x, y):
                    false.add(2)
                if (not prime or x in (2, 3, 5, 7, 11, 13, 17, 19, 23)) and y * z % x == 0 and y % x and z % x:
                    false.add(3)
            if gcd(x, y) * lcm(x, y) != x * y:
                false.add(4)
    return ', '.join(map(str, sorted(false))) or 'ไม่มี'
