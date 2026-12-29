"""ข้อ 13 — of the 12 pairs, a ∈ b holds for 5, so S has 7 members and P(S) has 2⁷.

``rest`` is the first number of the infinite set {rest, rest + 1, …}. ``check`` writes out S."""
PARAMS = {'rest': 2}
ANSWER = 128
VARIANTS = [{'rest': 3}, {'rest': 1}]


def solve(rest=2):
    inside = 0 + 2 + 2 + max(0, 3 - rest)
    return 2 ** (12 - inside)


def check(rest=2):
    sets = [set(), {0, 1}, {1, 2}, set(range(rest, 100))]
    S = [(a, i) for a in (0, 1, 2) for i, b in enumerate(sets) if a not in b]
    return sum(1 for _ in range(1 << len(S)))
