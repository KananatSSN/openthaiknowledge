"""Q16: tail feathers in chickens. H gives short (hen) feathering, h long (cock)
feathering, and only hh males are long-feathered. So an Hh male (A) and an hh
female (B) are both short, the paper's option ก."""


def solve(birds=(("male", "Hh"), ("female", "hh"))):
    return tuple("long" if sex == "male" and "H" not in genes else "short"
                 for sex, genes in birds)


def check(birds=(("male", "Hh"), ("female", "hh"))):
    table = {("HH", "male"): "short", ("HH", "female"): "short",
             ("Hh", "male"): "short", ("Hh", "female"): "short",
             ("hh", "male"): "long", ("hh", "female"): "short"}
    return tuple(table[genes, sex] for sex, genes in birds)


PARAMS = {"birds": (("male", "Hh"), ("female", "hh"))}
VARIANTS = [{"birds": (("male", "hh"), ("female", "hh"))},
            {"birds": (("female", "Hh"), ("male", "hh"))},
            {"birds": (("male", "HH"), ("male", "hh"))}]
ANSWER = solve(**PARAMS)
