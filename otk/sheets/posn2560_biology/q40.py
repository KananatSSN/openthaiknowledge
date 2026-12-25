"""Q40: which statement about fruits and seeds is right? Castor bean and maize store
food in endosperm (ง). Durian and longan are simple fruits, and rice stores food in
endosperm, not in a cotyledon.

The generator asks for the one fruit of a type, or the one seed with a given store."""

KIND = {"durian": "simple", "longan": "simple", "mango": "simple", "lotus": "aggregate",
        "custard_apple": "aggregate", "strawberry": "aggregate", "jackfruit": "multiple",
        "pineapple": "multiple", "mulberry": "multiple", "soybean": "cotyledon",
        "mung_bean": "cotyledon", "peanut": "cotyledon", "tamarind": "cotyledon",
        "rice": "endosperm", "maize": "endosperm", "castor": "endosperm", "coconut": "endosperm"}
# fruit: (one flower?, one ovary in each flower?)
FLOWERS = {"durian": (True, True), "longan": (True, True), "mango": (True, True),
           "lotus": (True, False), "custard_apple": (True, False), "strawberry": (True, False),
           "jackfruit": (False, True), "pineapple": (False, True), "mulberry": (False, True)}
FAMILY = {"soybean": "legume", "mung_bean": "legume", "peanut": "legume", "tamarind": "legume",
          "rice": "grass", "maize": "grass", "castor": "spurge", "coconut": "palm"}


def solve(items=("soybean", "peanut", "maize", "mung_bean"), kind="endosperm"):
    found = [i + 1 for i, item in enumerate(items) if KIND[item] == kind]
    return found[0] if len(found) == 1 else None


def check(items=("soybean", "peanut", "maize", "mung_bean"), kind="endosperm"):
    """Fruits by counting flowers and ovaries; seeds by plant family."""
    if kind in ("cotyledon", "endosperm"):
        fits = [(FAMILY[item] == "legume") == (kind == "cotyledon") for item in items]
    else:
        wanted = {"simple": (True, True), "aggregate": (True, False), "multiple": (False, True)}
        fits = [FLOWERS[item] == wanted[kind] for item in items]
    return fits.index(True) + 1 if sum(fits) == 1 else None


PARAMS = {"items": ("soybean", "peanut", "maize", "mung_bean"), "kind": "endosperm"}
VARIANTS = [{"items": ("rice", "castor", "coconut", "tamarind"), "kind": "cotyledon"},
            {"items": ("jackfruit", "durian", "lotus", "longan"), "kind": "aggregate"},
            {"items": ("mango", "pineapple", "strawberry", "custard_apple"), "kind": "simple"},
            {"items": ("mulberry", "longan", "lotus", "mango"), "kind": "multiple"}]
ANSWER = solve(**PARAMS)
