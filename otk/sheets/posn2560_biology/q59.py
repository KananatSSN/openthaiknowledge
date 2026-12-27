"""Q59: what sets the "waterfall centipede", first described from Thailand, apart from
other centipedes? It hunts its prey in water (ข). Scolopendra cataracta swims well.

The generator shows four arthropods and asks for one from a description."""

ANIMAL = {"one pair a segment": "centipede", "two pairs a segment": "millipede",
          "three pairs in all": "insect", "four pairs in all": "spider"}
# animal: (pairs of legs on a trunk segment or None, pairs in all or None, antennae?)
LEGS = {"centipede": (1, None, True), "millipede": (2, None, True), "insect": (None, 3, True),
        "spider": (None, 4, False)}


def solve(case="one pair a segment", parts=("centipede", "millipede", "insect", "spider")):
    return "ABCD"[parts.index(ANIMAL[case])]


def check(case="one pair a segment", parts=("centipede", "millipede", "insect", "spider")):
    number = {"one": 1, "two": 2, "three": 3, "four": 4}[case.split()[0]]
    column = 0 if case.endswith("segment") else 1
    found = [letter for letter, part in zip("ABCD", parts) if LEGS[part][column] == number]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "one pair a segment", "parts": ("centipede", "millipede", "insect", "spider")}
VARIANTS = [{"case": c, "parts": ("spider", "insect", "centipede", "millipede")}
            for c in ANIMAL if c != "one pair a segment"]
ANSWER = solve(**PARAMS)
