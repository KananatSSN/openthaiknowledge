"""ข้อ 17.3 — in G = {e, a, b} of order 3, a² = b and b² = a (a has order 3, so a² ∉ {e, a}).

A "show that" item; the answer records (a^k, b^k) for k = 2 as labels. ``solve`` uses b = a² and a³ = e (exponents mod 3);
``check`` multiplies in the (unique) table on {e, a, b}.
"""

from ._grp import power, tables

PARAMS = {"k": 2}
ANSWER = ("b", "a")
VARIANTS = [{"k": 4}, {"k": 3}, {"k": 5}]
NOTE = "A 'show that' item; recorded as the squares (a², b²)."
NAMES = {0: "e", 1: "a", 2: "b"}


def solve(k=2):
    return (NAMES[{0: 0, 1: 1, 2: 2}[k % 3]], NAMES[{0: 0, 1: 2, 2: 1}[k % 3]])


def check(k=2):
    found = {(NAMES[power(T, 1, k)], NAMES[power(T, 2, k)]) for T in tables(3)}
    return found.pop() if len(found) == 1 else None
