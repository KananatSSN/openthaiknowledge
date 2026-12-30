"""ข้อ 27 — Three moves are enough and two are not.

``check`` lets the number of moves grow from both ends; c is the row of cards."""
PARAMS = {'c': (3, 5, 2, 1, 4)}
ANSWER = 3
VARIANTS = [{'c': (4, 5, 3, 1, 2)}]


def solve(c=(3, 5, 2, 1, 4)):
    goal = tuple(sorted(c))
    seen, now, n = {c}, {c}, 0
    while goal not in seen:
        new = set()
        for t in now:
            for i in range(4):
                rest = t[:i] + t[i + 2:]
                new |= {rest[:j] + t[i:i + 2] + rest[j:] for j in range(4)}
        now = new - seen
        seen |= now
        n += 1
    return n


def check(c=(3, 5, 2, 1, 4)):
    # moving a pair is the same as swapping it with the cards next to it
    def near(t):
        for i in range(5):
            for j in range(i + 1, 5):
                for k in range(j + 1, 6):
                    if 2 in (j - i, k - j):
                        yield t[:i] + t[j:k] + t[i:j] + t[k:]
    one, other, n = {c}, {tuple(sorted(c))}, 0
    while not one & other:
        if n % 2:
            other |= {u for t in other for u in near(t)}
        else:
            one |= {u for t in one for u in near(t)}
        n += 1
    return n

