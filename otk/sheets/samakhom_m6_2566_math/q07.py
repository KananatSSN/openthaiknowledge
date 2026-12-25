"""ข้อ 7 — X ← Y is true only for X true and Y false, so A₂, …, A₂₅₆₆ are false and A₁ is true: 2565.

``n`` is the 2566. ``check`` keeps, for each truth value of Sₙ, the possible numbers of false sentences."""
PARAMS = {'n': 2566}
ANSWER = 2565
VARIANTS = [{'n': 1}, {'n': 2}, {'n': 77}]


def solve(n):
    return n - 1


def check(n):
    table = {(True, True): False, (True, False): True, (False, True): False, (False, False): False}
    now = {True: 1, False: 2}                             # bit k: k false sentences can happen
    for _ in range(n - 1):
        after = {True: 0, False: 0}
        for s, counts in now.items():
            for a in (True, False):
                after[table[s, a]] |= counts if a else counts << 1
        now = after
    v = now[True]
    return v.bit_length() - 1 if v.bit_count() == 1 else None
