"""Q11: which rows comparing cellulose and chitin are right? Only row 1 (ก):
cellulose is in algal walls and chitin in fungal walls. Cellulose is a straight
chain, and chitin's unit is N-acetylglucosamine, not glucose.

The generator asks which drawn chain is the named one and where it is found."""

FOUND_IN = {"cellulose": "algal wall", "chitin": "fungal wall"}
# (straight, branched, has nitrogen) of the drawn chains, for the check.
SHAPE = {"cellulose": (True, False, False), "chitin": (True, False, True),
         "amylose": (False, False, False), "glycogen": (False, True, False)}


def solve(name="chitin", parts=("cellulose", "chitin", "amylose", "glycogen")):
    return "ABCD"[parts.index(name)], FOUND_IN[name]


def check(name="chitin", parts=("cellulose", "chitin", "amylose", "glycogen")):
    wanted = (True, False, name == "chitin")
    letter = [x for x, part in zip("ABCD", parts) if SHAPE[part] == wanted]
    return letter[0], "fungal wall" if wanted[2] else "algal wall"


PARAMS = {"name": "chitin", "parts": ("cellulose", "chitin", "amylose", "glycogen")}
VARIANTS = [{"name": "cellulose", "parts": ("glycogen", "chitin", "amylose", "cellulose")},
            {"name": "chitin", "parts": ("chitin", "amylose", "cellulose", "glycogen")},
            {"name": "cellulose", "parts": ("amylose", "cellulose", "glycogen", "chitin")}]
ANSWER = solve(**PARAMS)
