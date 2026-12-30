"""ข้อ 12 — Henry is the second tallest, the fifth in the row.

``check`` sorts by height; h is Henry's 144 cm."""
PARAMS = {'h': 144}
ANSWER = 5
VARIANTS = [{'h': 130}]


def solve(h=144):
    row = (1, 3, 5, 2, 4)                # places from the shortest, from the front
    return row.index(1 + sum(v < h for v in (135, 125, 150, 115))) + 1


def check(h=144):
    names = sorted([(h, 'Henry'), (135, 'Matthew'), (125, 'Tommy'), (150, 'Eric'), (115, 'Walter')], reverse=True)
    heights_from_the_front = (5, 3, 1, 4, 2)    # places from the tallest
    return [names[k - 1][1] for k in heights_from_the_front].index('Henry') + 1

