"""ข้อ 7 — 150,103.

``check`` takes away the largest signs; a and b are the numbers."""
PARAMS = {'a': 534612, 'b': 384509}
ANSWER = 10
VARIANTS = [{'a': 534612, 'b': 384510}]


def solve(a=534612, b=384509):
    return sum(int(c) for c in str(a - b))


def check(a=534612, b=384509):
    left, count = a - b, 0
    for sign in (1000000, 100000, 10000, 1000, 100, 10, 1):
        while left >= sign:
            left -= sign
            count += 1
    return count

