"""Q49: what does a contact lens for short sight do to the light? It makes it fall on the
retina (ข). Short sight focuses in front of the retina, and a concave lens moves the
focus back.

Paper problem: the fovea (ค) is part of the retina, so ค is not strictly wrong; ข is
recorded. The generator asks for the lens and which way it moves the focus."""


def solve(focus=20, retina=24):
    """(lens, the way it moves the focus), from the focus in mm behind the cornea."""
    return ("concave", "back") if focus < retina else ("convex", "forward")


def check(focus=20, retina=24):
    """Add a small lens of each sign to the eye's power and see which one helps."""
    power, helps = 1336 / focus, []             # dioptres, in the eye's own fluid
    for lens, dioptres in (("concave", -1), ("convex", 1)):
        moved = 1336 / (power + dioptres)
        if abs(moved - retina) < abs(focus - retina):
            helps.append((lens, "back" if moved > focus else "forward"))
    return helps[0] if len(helps) == 1 else None


PARAMS = {"focus": 20, "retina": 24}
VARIANTS = [{"focus": 28, "retina": 24}, {"focus": 24, "retina": 26}, {"focus": 24, "retina": 22}]
ANSWER = solve(**PARAMS)
