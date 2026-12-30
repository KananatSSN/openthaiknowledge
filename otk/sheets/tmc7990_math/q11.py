"""ข้อ 11 — 64 + 32 − 1 = 95: fill the two largest and pour one litre away with the smallest. Two containers are
not enough: only 64 with 32 hold 95 litres, and they measure multiples of 32. (Without pouring water away it takes six.)

``check`` pours water between every pair of containers; v is the 95."""
from itertools import combinations, product

PARAMS = {'v': 95}
ANSWER = 3
VARIANTS = [{'v': 96}]


def solve(v=95):
    # shortest way to write v with signs
    for k in range(1, 8):
        for c in combinations((1, 2, 4, 8, 16, 32, 64), k):
            if any(sum(s * x for s, x in zip(signs, c)) == v for signs in product((1, -1), repeat=k)):
                return k
    return None


def check(v=95):
    for k in range(1, 4):
        for caps in combinations((1, 2, 4, 8, 16, 32, 64), k):
            if sum(caps) < v:
                continue
            start = (0,) * k
            seen, todo = {start}, [start]
            while todo:
                s = todo.pop()
                if sum(s) == v:
                    return k
                for i in range(k):
                    moves = [s[:i] + (0,) + s[i + 1:], s[:i] + (caps[i],) + s[i + 1:]]
                    for j in range(k):
                        if i != j:
                            m = min(s[i], caps[j] - s[j])
                            t = list(s)
                            t[i] -= m
                            t[j] += m
                            moves.append(tuple(t))
                    for t in moves:
                        if t not in seen:
                            seen.add(t)
                            todo.append(t)
    return None
