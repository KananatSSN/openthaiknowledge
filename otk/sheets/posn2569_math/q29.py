"""ข้อ 29 — switches 1..1013 end on unless divisible by 3 and not by 4 (760 on); switches 1014..2026 end on when even and not divisible
by 3, or divisible by 12 (507 − 169 + 84 = 422): 1182.

The answer is the count for n switches, the first h on, and passes on divisors (d₁ on, d₂ off, d₃ on). ``solve`` counts residues
over one period; ``check`` simulates."""

PARAMS = {'n': 2026, 'h': 1013, 'ds': (2, 3, 4)}
ANSWER = 1182
VARIANTS = [{'h': 500}, {'n': 1000, 'h': 300}, {'ds': (2, 5, 3)}]
NOTE = "Simulated as printed; the bank digest's 845 inverts the on/off conditions."


def solve(n=2026, h=1013, ds=(2, 3, 4)):
    from math import lcm
    P = lcm(*ds)
    def final(i, on):
        if i % ds[0] == 0:
            on = True
        if i % ds[1] == 0:
            on = False
        if i % ds[2] == 0:
            on = True
        return on
    def count(lo, hi, on):          # i in [lo, hi]
        tot = 0
        for r in range(P):
            if final(r if r else P, on):
                first = lo + ((r - lo) % P)
                if first <= hi:
                    tot += (hi - first) // P + 1
        return tot
    return count(1, h, True) + count(h + 1, n, False)


def check(n=2026, h=1013, ds=(2, 3, 4)):
    state = [None] + [i <= h for i in range(1, n + 1)]
    for i in range(1, n + 1):
        if i % ds[0] == 0 and not state[i]:
            state[i] = True
    for i in range(1, n + 1):
        if i % ds[1] == 0 and state[i]:
            state[i] = False
    for i in range(1, n + 1):
        if i % ds[2] == 0 and not state[i]:
            state[i] = True
    return sum(state[1:])
