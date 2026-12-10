"""ข้อ 14 — only 340 lies between 314 and 341 (option 3).

The answer is the option that fits between a and b. ``check`` walks from a to b looking for each option."""

PARAMS = {'a': 314, 'b': 341, 'opts': [313, 342, 340]}
ANSWER = 340
VARIANTS = [{'opts': [320, 342, 313]}, {'b': 400, 'opts': [313, 399, 401]}, {'a': 100, 'b': 120, 'opts': [99, 121, 105]}]


def solve(a=314, b=341, opts=[313, 342, 340]):
    hits = [x for x in opts if a < x < b]
    return hits[0] if len(hits) == 1 else None


def check(a=314, b=341, opts=[313, 342, 340]):
    hits = [x for x in opts if x in range(a + 1, b)]
    return hits[0] if len(hits) == 1 else None
