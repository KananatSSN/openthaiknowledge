"""ข้อ 23 — Six days for the first six games, then a day of rest for the last winner.

``check`` searches day by day; r is the 1 day of rest."""
PARAMS = {'r': 1}
ANSWER = 8
VARIANTS = [{'r': 2}]


def solve(r=1):
    # rounds one after the other: a winner of day d may play again from day d + r + 1
    ready = [d + r + 1 for d in range(1, 5)]
    day = 4
    while len(ready) > 1:
        ready.sort()
        day = max(day + 1, ready[1])
        ready = ready[2:] + [day + r + 1]
    return day


def check(r=1):
    # state: days until each team may play, one game a day at most; loop over the days
    states, day = {(0,) * 8}, 0
    while True:
        day += 1
        after = set()
        for s in states:
            for a in range(len(s) + 1):
                for b in range(a):
                    if a < len(s) and s[a] == s[b] == 0:
                        rest = [max(v - 1, 0) for k, v in enumerate(s) if k not in (a, b)] + [r]
                        after.add(tuple(sorted(rest)))
            after.add(tuple(sorted(max(v - 1, 0) for v in s)))
        states = after
        if any(len(s) == 1 for s in states):
            return day

