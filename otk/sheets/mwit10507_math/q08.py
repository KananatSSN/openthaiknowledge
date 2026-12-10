"""ข้อ 8 — the dolphin chant: verse k is "k dolphins", "k jumps", then k "splash"es (k + 2 students), so verse k starts at student
1 + k(k − 1)/2 + 2(k − 1); verse 20 starts at 229, so student 230 says "k jumps": of the options 220, 222, 224, 228, 230 only 230 does not
say "splash" (option 5).

The answer is the option. ``solve`` uses the verse starts; ``check`` chants student by student.
"""

PARAMS = {"options": (220, 222, 224, 228, 230)}
ANSWER = 230
VARIANTS = [{"options": (1, 3, 6)}, {"options": (10, 11, 12, 13)}, {"options": (100, 101, 102, 103, 104)}]
NOTE = "The chant's rule after student 7 is read from the first two verses; the options single out one student."


def _speakers(limit):
    out, k = set(), 1
    while True:
        s = 1 + k * (k - 1) // 2 + 2 * (k - 1)
        if s > limit:
            return out
        out |= {s, s + 1}
        k += 1


def solve(options=(220, 222, 224, 228, 230)):
    talk = _speakers(max(options))
    hits = [o for o in options if o in talk]
    return hits[0] if len(hits) == 1 else None


def check(options=(220, 222, 224, 228, 230)):
    said, k = [], 1
    while len(said) < max(options):
        said += ["dolphin", "jump"] + ["splash"] * k
        k += 1
    hits = [o for o in options if said[o - 1] != "splash"]
    return hits[0] if len(hits) == 1 else None
