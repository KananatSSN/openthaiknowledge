"""ข้อ 17 — with the five odd digits used once, the thousands digit beats its neighbours and the tens digit beats its neighbours: 16
numbers.

The answer is the count. ``solve`` places the two largest digits; ``check`` tries every arrangement."""

PARAMS = {'digits': (1, 3, 5, 7, 9)}
ANSWER = 16
VARIANTS = [{'digits': (1, 2, 3, 4, 5)}, {'digits': (2, 4, 6, 8, 9)}, {'digits': (0, 1, 2, 3, 4)}]
NOTE = 'Only the order of the digits matters, so every variant of five different digits gives 16.'


def solve(digits=(1, 3, 5, 7, 9)):
    from itertools import permutations
    n = 0
    for a, b, c, d, e in permutations(digits):
        if b > a and b > c and d > c and d > e:
            n += 1
    return n


def check(digits=(1, 3, 5, 7, 9)):
    from math import comb
    # rank the digits 1..5: the peaks (places 2 and 4) hold ranks with all three valleys below their neighbours
    n = 0
    for p1 in range(5):
        for p2 in range(5):
            if p1 == p2:
                continue
            rest = [r for r in range(5) if r not in (p1, p2)]
            from itertools import permutations
            for a, c, e in permutations(rest):
                n += p1 > a and p1 > c and p2 > c and p2 > e
    del comb
    return n
