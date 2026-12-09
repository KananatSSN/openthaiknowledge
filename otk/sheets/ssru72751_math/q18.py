"""ข้อ 7.2 — |G| = 4: a ≠ e has order 2 or 4 by Lagrange; if 4, then a² has order 2. So G has an element of order 2.

A "show that" item; the answer records "holds" for every group of order n (n = 4). ``solve`` uses Lagrange as above (it holds iff n is
even); ``check`` enumerates the group tables.
"""

from otk.sheets.ssru72745_math._grp import order, tables

PARAMS = {"n": 4}
ANSWER = "holds"
VARIANTS = [{"n": 2}, {"n": 6}, {"n": 3}]
NOTE = "A 'show that' item; recorded as the claim's truth for every group of order 4 (by enumerating their tables)."


def solve(n=4):
    return "holds" if n % 2 == 0 else "fails"


def check(n=4):
    return "holds" if all(any(order(T, x) == 2 for x in range(n)) for T in tables(n)) else "fails"
