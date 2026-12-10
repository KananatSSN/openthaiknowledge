"""ข้อ 29 — after the three steps a switch is on when (it started on or is even) and not a multiple of 3, or it is a multiple of 4; counting
by residues mod 12 over 1–1013 and 1014–2026 gives 1182.

The answer is the count for N switches, the first h on. ``solve`` counts with the rule; ``check`` runs the three steps."""

PARAMS = {'N': 2026, 'h': 1013}
ANSWER = 1182
VARIANTS = [{'h': 500}, {'N': 100, 'h': 50}, {'N': 999, 'h': 0}]


def solve(N=2026, h=1013):
    on = lambda n, start: ((start or n % 2 == 0) and n % 3 != 0) or n % 4 == 0
    def count(lo, hi, start):
        full, extra = divmod(hi - lo + 1, 12)
        per = [n for n in range(lo, lo + 12) if on(n, start)]
        return full * len(per) + sum(1 for n in range(lo, lo + extra) if on(n, start))
    return count(1, h, True) + count(h + 1, N, False)


def check(N=2026, h=1013):
    state = [None] + [i <= h for i in range(1, N + 1)]
    for i in range(1, N + 1):
        if i % 2 == 0 and not state[i]:
            state[i] = True
    for i in range(1, N + 1):
        if i % 3 == 0 and state[i]:
            state[i] = False
    for i in range(1, N + 1):
        if i % 4 == 0 and not state[i]:
            state[i] = True
    return sum(state[1:])
