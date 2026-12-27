"""Q106: which statement best reflects Mendel's idea? Every trait of a living thing is controlled
by genes (ข), which he called factors. DNA, linkage and incomplete dominance came later.

Paper problem: "every trait" is too strong, as the surroundings shape many traits. ข is still
the closest. The generator asks what each flower in his cross shows."""

PLANT = {"the factor was hidden": "white_grandchild",
         "two unlike factors": "first_generation",
         "pure dominant": "purple_parent",
         "pure recessive parent": "white_parent"}
# plant: (generation, factors)
FACTS = {"purple_parent": ("P", "AA"), "white_parent": ("P", "aa"), "first_generation": ("F1", "Aa"),
         "white_grandchild": ("F2", "aa")}


def solve(case="the factor was hidden", parts=("purple_parent", "white_parent", "first_generation", "white_grandchild")):
    return parts.index(PLANT[case]) + 1


def check(case="the factor was hidden", parts=("purple_parent", "white_parent", "first_generation", "white_grandchild")):
    wanted = {"the factor was hidden": lambda f: f == ("F2", "aa"),
              "two unlike factors": lambda f: f[1] == "Aa",
              "pure dominant": lambda f: f[1] == "AA",
              "pure recessive parent": lambda f: f == ("P", "aa")}[case]
    found = [mark for mark, part in enumerate(parts, 1) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "the factor was hidden", "parts": ("purple_parent", "white_parent", "first_generation", "white_grandchild")}
VARIANTS = [{"case": c, "parts": ("first_generation", "purple_parent", "white_grandchild", "white_parent")}
            for c in PLANT if c != "the factor was hidden"]
ANSWER = solve(**PARAMS)
