"""ข้อ 40 — the mean is x₅₀, so the distances to x₅₀ below and above add to the same: choice 3. Choice 2 has the wrong sign on one side; 1 and 4 need not hold.

``data`` is a small sorted sample with an odd number of values that stands for the 99. The answer lists the choices that hold in it."""
PARAMS = {'data': (0, 1, 5, 6, 13)}
ANSWER = (3,)
VARIANTS = [{'data': (1, 2, 3, 4, 5)}, {'data': (0, 1, 5, 6, 8)}, {'data': (2, 2, 2)}]


def solve(data):
    m = data[len(data) // 2]
    low, high = data[:len(data) // 2], data[len(data) // 2 + 1:]
    squares = lambda v: sum(x * x - 2 * m * x + m * m for x in v)
    # the low part is never above m, so 1 and 2 need every number equal
    flat = data[0] == data[-1]
    return tuple(i for i, r in enumerate((flat, flat, sum(data) == m * len(data), squares(low) == squares(high)), 1) if r)


def check(data):
    k = len(data) // 2
    d = [data[k] - x for x in data]
    halves = lambda v: sum(v[:k]) == sum(v[k + 1:])
    right = (halves(data), halves(d), halves([abs(x) for x in d]), halves([x * x for x in d]))
    return tuple(i for i, r in enumerate(right, 1) if r)
