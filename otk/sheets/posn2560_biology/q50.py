"""Q50: which part of the ear strengthens the vibration? One of the small bones.

Paper problem: incus (ก) and stapes (ข) are both links of the same lever. ข is recorded,
because the stapes delivers the force to the small oval window. The generator treats the
three bones as one part."""

DOES = {"strengthens": "ossicles", "first to vibrate": "eardrum", "senses turning": "canals",
        "makes nerve signals": "cochlea"}
# part: (region of the ear, sound passes through it?, has hair cells?)
FACTS = {"eardrum": ("outer edge", True, False), "ossicles": ("middle", True, False),
         "cochlea": ("inner", True, True), "canals": ("inner", False, True)}


def solve(job="strengthens", parts=("eardrum", "ossicles", "canals", "cochlea")):
    return parts.index(DOES[job]) + 1


def check(job="strengthens", parts=("eardrum", "ossicles", "canals", "cochlea")):
    wanted = {"strengthens": lambda where, sound, hair: where == "middle" and sound,
              "first to vibrate": lambda where, sound, hair: where == "outer edge",
              "senses turning": lambda where, sound, hair: hair and not sound,
              "makes nerve signals": lambda where, sound, hair: hair and sound}[job]
    found = [i + 1 for i, part in enumerate(parts) if wanted(*FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"job": "strengthens", "parts": ("eardrum", "ossicles", "canals", "cochlea")}
VARIANTS = [{"job": j, "parts": ("cochlea", "canals", "eardrum", "ossicles")}
            for j in DOES if j != "strengthens"]
ANSWER = solve(**PARAMS)
