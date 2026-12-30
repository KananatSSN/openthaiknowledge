"""ข้อ 18 — 25(N + 5) = 20N + 150 gives N = 5, so there are 10 workers now.

``check`` searches the number; more is the added total of ages."""
PARAMS = {'more': 150}
ANSWER = 10
VARIANTS = [{'more': 170}]


def solve(more=150):
    return (more - 125) // 5 + 5


def check(more=150):
    found = [n + 5 for n in range(1, 200) if (20 * n + more) == 25 * (n + 5)]
    assert len(found) == 1
    return found[0]
