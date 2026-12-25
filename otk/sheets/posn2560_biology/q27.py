"""Q27: how much plasma has a person of 50 kg? Blood is about 8% of body mass, 4 L,
and plasma about 55% of that: 2.2 L, the paper's option ก.

The generator gives the red cell share on a tube of spun blood."""

from fractions import Fraction


def solve(mass=50, cells=45, part="plasma"):
    """Litres, taking 1 kg of blood as 1 L."""
    share = cells if part == "cells" else 100 - cells
    return Fraction(mass * 8 * share, 10000)


def check(mass=50, cells=45, part="plasma"):
    """Work in millilitres, one percent of the tube at a time."""
    slice_ml = Fraction(mass * 1000 * 8, 100) / 100
    volume = {"cells": Fraction(0), "plasma": Fraction(0)}
    for percent in range(100):
        volume["cells" if percent < cells else "plasma"] += slice_ml
    return volume[part] / 1000


PARAMS = {"mass": 50, "cells": 45, "part": "plasma"}
VARIANTS = [{"mass": 60, "cells": 40, "part": "plasma"}, {"mass": 75, "cells": 60, "part": "cells"},
            {"mass": 50, "cells": 30, "part": "cells"}]
ANSWER = solve(**PARAMS)
