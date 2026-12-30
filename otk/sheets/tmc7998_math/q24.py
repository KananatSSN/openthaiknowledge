"""ข้อ 24 — The losing numbers leave 0 or 2 when divided by 8 and 2021 leaves 5: taking 3 or 5 both win. The key gives only 3.

``check`` plays the game backwards from 0; n is the 2021."""
PARAMS = {'n': 2021}
ANSWER = (3, 5)
VARIANTS = [{'n': 2022}]


def solve(n=2021):
    assert all(any((r - t) % 8 in (0, 2) for t in (1, 3, 4, 5, 7)) != (r in (0, 2)) for r in range(8))
    return tuple(t for t in (1, 3, 4, 5, 7) if (n - t) % 8 in (0, 2))


def check(n=2021):
    win = []
    for m in range(n + 1):
        win.append(any(m >= t and not win[m - t] for t in (1, 3, 4, 5, 7)))
    return tuple(t for t in (1, 3, 4, 5, 7) if not win[n - t])

