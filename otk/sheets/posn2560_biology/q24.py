"""Q24: which animal has no respiratory pigment in its blood? The honeybee (ค): an
insect's tracheae carry oxygen straight to the cells. Sea bass and frogs have
haemoglobin, and sea crabs have haemocyanin."""

PIGMENT = {"sea_bass": "haemoglobin", "frog": "haemoglobin", "earthworm": "haemoglobin",
           "snake": "haemoglobin", "sea_crab": "haemocyanin", "prawn": "haemocyanin",
           "squid": "haemocyanin", "honeybee": "none", "grasshopper": "none", "butterfly": "none"}
GROUP = {"sea_bass": "vertebrate", "frog": "vertebrate", "snake": "vertebrate",
         "earthworm": "annelid", "sea_crab": "crustacean", "prawn": "crustacean",
         "squid": "cephalopod", "honeybee": "insect", "grasshopper": "insect", "butterfly": "insect"}
METAL = {"vertebrate": "iron", "annelid": "iron", "crustacean": "copper", "cephalopod": "copper",
         "insect": None}


def solve(animals=("sea_bass", "frog", "honeybee", "sea_crab"), pigment="none"):
    found = [i + 1 for i, animal in enumerate(animals) if PIGMENT[animal] == pigment]
    return found[0] if len(found) == 1 else None


def check(animals=("sea_bass", "frog", "honeybee", "sea_crab"), pigment="none"):
    """Go by the animal's group and the metal its blood uses to carry oxygen."""
    metal = {"none": None, "haemoglobin": "iron", "haemocyanin": "copper"}[pigment]
    found = [i + 1 for i, animal in enumerate(animals) if METAL[GROUP[animal]] == metal]
    return found[0] if len(found) == 1 else None


PARAMS = {"animals": ("sea_bass", "frog", "honeybee", "sea_crab"), "pigment": "none"}
VARIANTS = [{"animals": ("squid", "snake", "butterfly", "earthworm"), "pigment": "haemocyanin"},
            {"animals": ("prawn", "grasshopper", "earthworm", "honeybee"), "pigment": "haemoglobin"},
            {"animals": ("prawn", "squid", "snake", "grasshopper"), "pigment": "none"}]
ANSWER = solve(**PARAMS)
