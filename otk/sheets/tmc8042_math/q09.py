"""ข้อ 9 — The sums of degrees are 14, 47 and 21; odd sums are impossible, and 4, 3, 3, 2, 2 can be drawn: only event 1.

``check`` uses the Erdős–Gallai test; last is the number of friends of the sixth pupil."""
PARAMS = {'last': 5}
ANSWER = '1'
VARIANTS = [{'last': 4}]


def solve(last=5):
    # connect the largest degree to the next ones again and again
    def drawable(d):
        d = sorted(d, reverse=True)
        while d and d[0] > 0:
            first, d = d[0], d[1:]
            if first > len(d):
                return False
            d = sorted([v - 1 for v in d[:first]] + d[first:], reverse=True)
            if d[-1] < 0:
                return False
        return True
    events = {'1': [4, 3, 3, 2, 2], '2': [4] * 2 + [5] * 3 + [6] * 4, '3': [4, 4, 2, 3, 3, last]}
    return ', '.join(k for k, d in events.items() if drawable(d))


def check(last=5):
    good = []
    for name, d in (('1', [4, 3, 3, 2, 2]), ('2', [4] * 2 + [5] * 3 + [6] * 4), ('3', [4, 4, 2, 3, 3, last])):
        d = sorted(d, reverse=True)
        if sum(d) % 2 == 0 and all(sum(d[:k]) <= k * (k - 1) + sum(min(v, k) for v in d[k:]) for k in range(1, len(d) + 1)):
            good.append(name)
    return ', '.join(good)
