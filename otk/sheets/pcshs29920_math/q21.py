"""ข้อ 3.1 — Jiab says 307, so Mac counts the numbers ≡ 0 (mod 4); he claps for multiples of 12 from 300 to 948: 55 times.

The answer is Mac's claps. ``check`` plays the game."""

PARAMS = {'lo': 300, 'hi': 950, 'jiab': 307, 'k': 3}
ANSWER = 55
VARIANTS = [{'hi': 800}, {'jiab': 306}, {'k': 7}]


def solve(lo=300, hi=950, jiab=307, k=3):
    import math
    r = (jiab + 1) % 4                      # Mac follows Jiab
    step = math.lcm(4, k)
    first = next(x for x in range(lo, lo + step + 4) if x % 4 == r and x % k == 0)
    return 0 if first > hi else (hi - first) // step + 1


def check(lo=300, hi=950, jiab=307, k=3):
    people = ["J", "M", "K", "D"]
    start = (people.index("J") - (jiab - lo)) % 4
    return sum(1 for x in range(lo, hi + 1) if people[(start + x - lo) % 4] == "M" and x % k == 0)
