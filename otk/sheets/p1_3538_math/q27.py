"""ข้อ 27 — the pots differ by 3 pink, 2 white and 1 purple; topping up the smaller side of each makes 6 flowers to buy (option 2).

Each pot is a list of counts by kind. The answer is the fewest flowers to buy so both pots match. ``check`` adds one flower at a time to whichever pot is short."""

PARAMS = {'a': [4, 2, 2], 'b': [1, 4, 3]}
ANSWER = 6
VARIANTS = [{'a': [4, 2, 5]}, {'b': [4, 2, 2]}, {'a': [0, 0, 9], 'b': [3, 3, 3]}]


def solve(a=[4, 2, 2], b=[1, 4, 3]):
    return sum(abs(x - y) for x, y in zip(a, b))


def check(a=[4, 2, 2], b=[1, 4, 3]):
    a, b, k = list(a), list(b), 0
    for i in range(len(a)):
        while a[i] != b[i]:
            if a[i] < b[i]:
                a[i] += 1
            else:
                b[i] += 1
            k += 1
    return k
