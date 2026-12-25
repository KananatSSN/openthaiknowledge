"""Q115: which example of inheritance is right? ABO blood groups, multiple alleles (ข). Skin and
eye colour follow several genes, and fowls' combs follow two genes that interact."""

from otk.sets._support.inheritance_diagrams import BLOOD_GROUPS, antigens

CELL = {"both alleles show": "group_ab",
        "homozygous recessive": "group_o",
        "only anti-B": "group_a",
        "only anti-A": "group_b"}
# group: the plasma holds antibodies against the antigens its own red cells lack
FACTS = {name: "".join(sorted({"A", "B"} - set(antigens(name)))) for name in BLOOD_GROUPS}


def solve(case="both alleles show", parts=("group_a", "group_b", "group_ab", "group_o")):
    return "ABCD"[parts.index(CELL[case])]


def check(case="both alleles show", parts=("group_a", "group_b", "group_ab", "group_o")):
    wanted = {"both alleles show": lambda f: f == "",
              "homozygous recessive": lambda f: f == "AB",
              "only anti-B": lambda f: f == "B",
              "only anti-A": lambda f: f == "A"}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "both alleles show", "parts": ("group_a", "group_b", "group_ab", "group_o")}
VARIANTS = [{"case": c, "parts": ("group_ab", "group_a", "group_o", "group_b")}
            for c in CELL if c != "both alleles show"]
ANSWER = solve(**PARAMS)
