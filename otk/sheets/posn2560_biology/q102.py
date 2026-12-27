"""Q102: what is water like after eutrophication? Its BOD is high (ข). Nutrients feed a bloom of
algae; when they die, decomposers use up the oxygen, so DO is low. The water is not clear."""

POND = {"high BOD, low DO": "rotting",
        "light shut out": "bloom",
        "nutrients arriving": "feeding",
        "few nutrients": "clear"}
# pond: (nutrients added?, many algae?, much dead matter?)
FACTS = {"clear": (False, False, False), "feeding": (True, False, False), "bloom": (True, True, False),
         "rotting": (True, False, True)}


def solve(case="high BOD, low DO", parts=("clear", "feeding", "bloom", "rotting")):
    return "ABCD"[parts.index(POND[case])]


def check(case="high BOD, low DO", parts=("clear", "feeding", "bloom", "rotting")):
    wanted = {"high BOD, low DO": lambda f: f[2],
              "light shut out": lambda f: f[1],
              "nutrients arriving": lambda f: f == (True, False, False),
              "few nutrients": lambda f: not f[0]}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "high BOD, low DO", "parts": ("clear", "feeding", "bloom", "rotting")}
VARIANTS = [{"case": c, "parts": ("bloom", "clear", "rotting", "feeding")}
            for c in POND if c != "high BOD, low DO"]
ANSWER = solve(**PARAMS)
