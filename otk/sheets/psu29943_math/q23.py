"""ข้อ 23 — choices 1-4 each say "every later choice is false", choice 5 says "every earlier choice is true". Exactly one true: if choice
4 is true then 5 is false (1-3 are false) and 1-3 are false because 4 is true — consistent; no other choice works. The answer is
choice 4 (by position; choices 1-4 share their text).

The answer is the choice's number. ``n`` is the number of choices. ``solve`` uses the pattern (the second-last); ``check`` tries every
truth assignment."""

PARAMS = {'n': 5}
ANSWER = 4
VARIANTS = [{'n': 4}, {'n': 6}, {'n': 8}]


def solve(n=5):
    return n - 1


def check(n=5):
    from itertools import product
    good = []
    for t in product((False, True), repeat=n):
        if sum(t) != 1:
            continue
        says = [all(not x for x in t[i + 1:]) for i in range(n - 1)] + [all(t[: n - 1])]
        if list(says) == list(t):
            good.append(t.index(True) + 1)
    return good[0] if len(good) == 1 else None
