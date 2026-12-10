"""ข้อ 27 — with 1357 the leftover 9 needs two evens summing to 6, but then the even triple is not consecutive; with 3579 the leftover 1 needs
evens summing to 14 (6 and 8), the triple is 4, 2, 0 and the tail 8, 6, 1: the last five digits are 20861.

The answer is the tuple of possible last-five strings for tail sum t. ``check`` searches all digit orders of the last six places."""

PARAMS = {'t': 15}
ANSWER = ("20861",)
VARIANTS = [{'t': 9}, {'t': 13}, {'t': 11}]
NOTE = 'Variants change the tail sum, so some return no code or several.'


def solve(t=15):
    out = []
    for odd in ((1, 3, 5, 7), (3, 5, 7, 9)):
        for ev in ((8, 6, 4), (6, 4, 2), (4, 2, 0)):
            rest = sorted(set(range(10)) - set(odd) - set(ev), reverse=True)
            if sum(rest) == t:
                out.append("".join(map(str, ev[1:] + tuple(rest))))
    return tuple(sorted(out))


def check(t=15):
    from itertools import permutations
    out = set()
    for odd in ((1, 3, 5, 7), (3, 5, 7, 9)):
        left = [d for d in range(10) if d not in odd]
        for p in permutations(left):
            ev, tail = p[:3], p[3:]
            if all(x % 2 == 0 for x in ev) and ev[0] - ev[1] == 2 and ev[1] - ev[2] == 2 \
                    and tail[0] > tail[1] > tail[2] and sum(tail) == t:
                out.add("".join(map(str, p[1:])))
    return tuple(sorted(out))
