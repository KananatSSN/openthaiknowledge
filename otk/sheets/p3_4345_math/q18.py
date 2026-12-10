"""ข้อ 18 — week 3 made twice weeks 1 and 2 together: 2 × (1,397 + 2,109) = 7,012 pairs (option 1).

The stem's wording is read as "week 3 made 2 times (week 1 together with week 2)", as the key does; the other reading (twice week 1, total of all three weeks) gives 6,300, which is not offered. The answer is 2 × (w1 + w2). ``check`` adds the doubled weeks one at a time."""

PARAMS = {'w1': 1397, 'w2': 2109, 'k': 2}
ANSWER = 7012
VARIANTS = [{'w1': 1500}, {'k': 3}, {'w1': 120, 'w2': 345, 'k': 4}]
NOTE = 'The stem is read as week 3 = 2 × (week 1 + week 2), as the key does; the other reading gives 6,300, which no option offers.'


def solve(w1=1397, w2=2109, k=2):
    return k * (w1 + w2)


def check(w1=1397, w2=2109, k=2):
    t = 0
    for _ in range(k):
        t += w1
        t += w2
    return t
