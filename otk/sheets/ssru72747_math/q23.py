"""ข้อ 16.2 — the subgroups of the cyclic Z₂₂* (order 10): {1}; {1, 21}; {1, 3, 5, 9, 15}; Z₂₂*.

The answer is the subgroups as sorted tuples, smallest first. ``solve`` takes {x : x^d = 1} for d | 10; ``check`` collects the distinct ⟨g⟩.
"""

from ._units import subgroups, subgroups_brute

PARAMS = {"n": 22}
ANSWER = ((1,), (1, 21), (1, 3, 5, 9, 15), (1, 3, 5, 7, 9, 13, 15, 17, 19, 21))
VARIANTS = [{"n": 10}, {"n": 14}, {"n": 18}]


def solve(n=22):
    return subgroups(n)


def check(n=22):
    return subgroups_brute(n)
