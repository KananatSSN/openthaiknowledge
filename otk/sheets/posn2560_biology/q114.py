"""Q114: what is right about incomplete dominance? Neither allele is dominant or recessive (ก).
The hybrid is in between, not both at once, and two hybrids give 1 : 2 : 1."""

from otk.sets._support.inheritance_diagrams import HYBRIDS

CROSS = {"incomplete dominance": "blended",
         "codominance": "both_seen",
         "red is dominant": "red_hides_white",
         "white is dominant": "white_hides_red"}
# cross of red and white: (does the hybrid look like a parent?, is red seen?, is white seen?)
FACTS = {name: (look in ("red", "white"), "red" in look, "white" in look) for name, look in HYBRIDS.items()}


def solve(case="incomplete dominance", parts=("red_hides_white", "blended", "both_seen", "white_hides_red")):
    return "ABCD"[parts.index(CROSS[case])]


def check(case="incomplete dominance", parts=("red_hides_white", "blended", "both_seen", "white_hides_red")):
    wanted = {"incomplete dominance": lambda f: f == (False, False, False),
              "codominance": lambda f: f == (False, True, True),
              "red is dominant": lambda f: f[0] and f[1],
              "white is dominant": lambda f: f[0] and f[2]}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "incomplete dominance", "parts": ("red_hides_white", "blended", "both_seen", "white_hides_red")}
VARIANTS = [{"case": c, "parts": ("both_seen", "red_hides_white", "white_hides_red", "blended")}
            for c in CROSS if c != "incomplete dominance"]
ANSWER = solve(**PARAMS)
