"""ข้อ 4.1 — in a group, a ∗ a = a ⇒ a = e (multiply by a⁻¹).

A proof item; the answer records "holds" for every group of order n (n = 6). ``check`` enumerates the group tables of order n and finds
every idempotent.
"""

from otk.sheets.ssru72745_math._grp import tables

PARAMS = {"n": 6}
ANSWER = "holds"
VARIANTS = [{"n": 4}, {"n": 5}, {"n": 3}]
NOTE = "A proof; recorded as the claim's truth in every group of order 6 (by enumerating their tables)."


def solve(n=6):
    return "holds"


def check(n=6):
    return "holds" if all(T[a][a] != a or a == 0 for T in tables(n) for a in range(n)) else "fails"
