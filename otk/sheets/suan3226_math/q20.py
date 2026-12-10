"""ข้อ 20 — angles summing to 180 allow at most one angle of 90° or more, so at least two are acute (ก true) and an obtuse triangle has
exactly one obtuse angle (ข true): option 1.

The answer is the option. ``check`` tries every triangle with whole-degree angles."""

PARAMS = {'total': 180}
ANSWER = 1
VARIANTS = [{'total': 181}, {'total': 200}, {'total': 120}]
NOTE = 'Variants pose the statements for three whole-degree angles with another total.'


def solve(total=180):
    a = all(sum(x < 90 for x in (p, q, total - p - q)) >= 2 for p in range(1, total) for q in range(1, total - p))
    b = all(sum(x > 90 for x in (p, q, total - p - q)) <= 1 for p in range(1, total) for q in range(1, total - p))
    return {(True, True): 1, (True, False): 2, (False, True): 3, (False, False): 4}[(a, b)]


def check(total=180):
    # two angles of at least 90 (or above 90, i.e. 91 whole degrees) leave a positive third only if the total allows it
    a = not (90 + 90 + 1 <= total)
    b = not (91 + 91 + 1 <= total)
    return 1 if a and b else 2 if a else 3 if b else 4
