"""Q38: which of three statements hold? Only the third, that an embryo sac has 3
antipodals, 2 polar nuclei, 2 synergids and 1 egg (ข). Pollen is haploid, and a perfect
flower needs only stamens and pistil.

The generator numbers the parts of an embryo sac."""

PART = {"makes embryo": "egg", "makes endosperm": "polar", "guides tube": "synergid",
        "far end": "antipodal"}
# part: (how many, end of the sac, sets of chromosomes after a sperm joins, or None)
SAC = {"egg": (1, "near", 2), "synergid": (2, "near", None), "polar": (2, "middle", 3),
       "antipodal": (3, "far", None)}


def solve(case="makes embryo", parts=("egg", "synergid", "polar", "antipodal")):
    return parts.index(PART[case]) + 1


def check(case="makes embryo", parts=("egg", "synergid", "polar", "antipodal")):
    assert sum(count for count, _, _ in SAC.values()) == 2 ** 3     # three mitoses of one spore
    wanted = {"makes embryo": lambda s: s[2] == 2, "makes endosperm": lambda s: s[2] == 3,
              "guides tube": lambda s: s[1] == "near" and s[2] is None,
              "far end": lambda s: s[1] == "far"}[case]
    found = [i + 1 for i, part in enumerate(parts) if wanted(SAC[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "makes embryo", "parts": ("egg", "synergid", "polar", "antipodal")}
VARIANTS = [{"case": c, "parts": ("antipodal", "polar", "egg", "synergid")}
            for c in PART if c != "makes embryo"]
ANSWER = solve(**PARAMS)
