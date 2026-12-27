"""Q91: whose embryo is pictured, a hollow ball with a clump of cells inside at one side? The
house mouse's (ง). The clump, the inner cell mass, is found in the blastocyst of mammals."""

ANIMAL = {"inner cell mass": "mouse",
          "one even layer": "urchin",
          "yolky lower cells": "frog",
          "flat disc on yolk": "bird"}
# animal: (yolk in the egg, does a layer outside the embryo proper form first?)
FACTS = {"urchin": ("little", False), "frog": ("some", False), "bird": ("much", False), "mouse": ("little", True)}


def solve(case="inner cell mass", parts=("urchin", "frog", "bird", "mouse")):
    return "ABCD"[parts.index(ANIMAL[case])]


def check(case="inner cell mass", parts=("urchin", "frog", "bird", "mouse")):
    wanted = {"inner cell mass": lambda f: f[1],
              "one even layer": lambda f: f == ("little", False),
              "yolky lower cells": lambda f: f[0] == "some",
              "flat disc on yolk": lambda f: f[0] == "much"}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "inner cell mass", "parts": ("urchin", "frog", "bird", "mouse")}
VARIANTS = [{"case": c, "parts": ("bird", "urchin", "mouse", "frog")}
            for c in ANIMAL if c != "inner cell mass"]
ANSWER = solve(**PARAMS)
