"""ข้อ 17 — |G| = 6: an element a ≠ e has order 2, 3 or 6 by Lagrange, and if it is 6 then a³ has order 2; so some element has order 2 or 3.

A "show that" item; the answer records "holds" for every group of order n (n = 6). ``solve`` uses Lagrange as above (it holds when 2 or
3 divides n); ``check`` enumerates the group tables of order n.
"""

from otk.sheets.ssru72745_math._grp import order, tables

PARAMS = {"n": 6}
ANSWER = "holds"
VARIANTS = [{"n": 4}, {"n": 5}, {"n": 3}]
NOTE = "A 'show that' item; recorded as the claim's truth for every group of order 6 (by enumerating their tables)."


def solve(n=6):
    return "holds" if n % 2 == 0 or n % 3 == 0 else "fails"


def check(n=6):
    ok = all(any(order(T, x) in (2, 3) for x in range(n)) for T in tables(n))
    return "holds" if ok else "fails"
