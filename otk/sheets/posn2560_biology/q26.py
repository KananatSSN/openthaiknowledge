"""Q26: what follows if the bicuspid valve leaks? Part of each beat goes back into
the left atrium, so less enters the aorta and systolic pressure falls (ง).

The generator describes the effect of a leak and asks for the numbered valve."""

LEAK = {"systolic falls": "bicuspid", "diastolic falls": "aortic",
        "neck veins pulse": "tricuspid", "right ventricle refills": "pulmonary"}
# valve: (chamber before it, what lies after it)
BETWEEN = {"tricuspid": ("right atrium", "right ventricle"),
           "pulmonary": ("right ventricle", "pulmonary artery"),
           "bicuspid": ("left atrium", "left ventricle"), "aortic": ("left ventricle", "aorta")}
# effect: (where the blood falls back to, is the ventricle squeezing at the time?)
BACKFLOW = {"systolic falls": ("left atrium", True), "diastolic falls": ("left ventricle", False),
            "neck veins pulse": ("right atrium", True),
            "right ventricle refills": ("right ventricle", False)}


def solve(effect="systolic falls", parts=("tricuspid", "pulmonary", "bicuspid", "aortic")):
    return parts.index(LEAK[effect]) + 1


def check(effect="systolic falls", parts=("tricuspid", "pulmonary", "bicuspid", "aortic")):
    """A valve should be shut while blood is pushed back at it; find the one that is."""
    lands_in, squeezing = BACKFLOW[effect]
    found = [i + 1 for i, part in enumerate(parts) if BETWEEN[part][0] == lands_in
             and squeezing == ("ventricle" in BETWEEN[part][1])]
    return found[0] if len(found) == 1 else None


PARAMS = {"effect": "systolic falls", "parts": ("tricuspid", "pulmonary", "bicuspid", "aortic")}
VARIANTS = [{"effect": "diastolic falls", "parts": ("aortic", "bicuspid", "pulmonary", "tricuspid")},
            {"effect": "neck veins pulse", "parts": ("pulmonary", "aortic", "bicuspid", "tricuspid")},
            {"effect": "right ventricle refills",
             "parts": ("bicuspid", "tricuspid", "pulmonary", "aortic")}]
ANSWER = solve(**PARAMS)
