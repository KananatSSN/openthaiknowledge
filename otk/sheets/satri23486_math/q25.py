"""ข้อ 25 — house 2 is red and yellow is beside it; blue is not at an end, so blue is 3 and yellow 1, green 4. D lives in blue (3),
A lives below blue and not in red, so A is in 1 (yellow); C is not in red, so C is in 4 and B in 2. ก is false, ข true: option 3.

The answer is the option. ``check`` tries every arrangement of colours and children."""

PARAMS = {'red': 2}
ANSWER = 3
VARIANTS = [{'red': 3}, {'red': 1}, {'red': 4}]
NOTE = 'Variants move the red house.'


def solve(red=2):
    from itertools import permutations
    out = set()
    for col in permutations(("R", "Y", "G", "B")):
        if col[red - 1] != "R" or col[0] == "B" or col[3] == "B":
            continue
        ry = abs(col.index("Y") - col.index("R")) == 1
        if not ry:
            continue
        blue = col.index("B")
        for kids in permutations("ABCD"):
            h = {k: i for i, k in enumerate(kids)}
            if h["A"] < blue and col[h["A"]] != "R" and col[h["D"]] == "B" and col[h["C"]] != "R":
                out.add((col[h["A"]] == "G", h["C"] == 3))
    if len(out) != 1:
        return None
    s1, s2 = out.pop()
    return {(True, True): 1, (True, False): 2, (False, True): 3, (False, False): 4}[(s1, s2)]


def check(red=2):
    from itertools import permutations
    res = set()
    for kids in permutations("ABCD"):
        for col in permutations(("R", "Y", "G", "B")):
            ok = (col[red - 1] == "R" and "B" not in (col[0], col[3]) and abs(col.index("Y") - col.index("R")) == 1
                  and kids.index("A") < col.index("B") and col[kids.index("A")] != "R" and col[kids.index("D")] == "B"
                  and col[kids.index("C")] != "R")
            if ok:
                res.add((col[kids.index("A")] == "G", kids.index("C") == 3))
    if len(res) != 1:
        return None
    s1, s2 = res.pop()
    return {(True, True): 1, (True, False): 2, (False, True): 3, (False, False): 4}[(s1, s2)]
