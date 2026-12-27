"""Q32: what is right about plant hormones? IAA is made at the shoot tip and carried
towards the root (ก). Zeatin does rise from the root tips, but in the xylem.

The generator numbers four paths on a plant and asks for one hormone's."""

# hormone: (made at, goes to, carried by)
PATH = {"auxin": ("shoot tip", "root", "parenchyma"), "cytokinin": ("root tip", "shoot", "xylem"),
        "ethylene": ("ripe fruit", "other fruit", "air"),
        "abscisic_acid": ("dry leaf", "guard cells", "leaf tissue")}
# What each drawn arrow shows: (start, direction or medium).
DRAWN = {"auxin": ("shoot", "down"), "cytokinin": ("root", "up"), "ethylene": ("fruit", "gas"),
         "abscisic_acid": ("leaf", "pore closes")}


def solve(hormone="auxin", parts=("auxin", "cytokinin", "ethylene", "abscisic_acid")):
    return parts.index(hormone) + 1


def check(hormone="auxin", parts=("auxin", "cytokinin", "ethylene", "abscisic_acid")):
    """Match the hormone's source to the organ its arrow starts from."""
    source = PATH[hormone][0].split()
    found = [i + 1 for i, part in enumerate(parts) if DRAWN[part][0] in source]
    return found[0] if len(found) == 1 else None


PARAMS = {"hormone": "auxin", "parts": ("auxin", "cytokinin", "ethylene", "abscisic_acid")}
VARIANTS = [{"hormone": h, "parts": ("abscisic_acid", "ethylene", "auxin", "cytokinin")}
            for h in PATH if h != "auxin"]
ANSWER = solve(**PARAMS)
