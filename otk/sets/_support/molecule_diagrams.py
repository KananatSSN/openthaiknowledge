"""What the glucose-store, membrane-tail, ribonuclease, polysaccharide and protein-change plates show.

Drawn by ``otk.pictures.molecule_pictures``. A question reads its answer from the same
spec the picture is drawn from.
"""

from __future__ import annotations

from .process_diagrams import Marked

#: Eight orders in which every part stands twice in every place.
_ORDERS = tuple(tuple(base[(i + k) % 4] for i in range(4))
                for base in ((0, 1, 2, 3), (0, 2, 1, 3)) for k in range(4))


def balanced(prefix: str, parts: tuple[str, ...]) -> tuple[Marked, ...]:
    """Eight plates of four parts; all 24 orders would add little but drawing time."""
    return tuple(Marked(f"{prefix}_{''.join(str(k + 1) for k in order)}",
                        tuple(parts[k] for k in order)) for order in _ORDERS)


#: The same 48 glucose units, in this many separate molecules.
GLUCOSE_UNITS = 48
STORES = {"free_glucose": 48, "maltose": 24, "short_chains": 8, "glycogen": 1}
#: Double bonds in each drawn tail of 18 carbons, and the melting point (°C) of that fatty acid.
TAILS = {"no_double": (0, 70), "one_double": (1, 16), "two_double": (2, -5), "three_double": (3, -11)}
RNASE_STATES = ("native", "unfolded_linked", "unfolded_reduced", "scrambled")
GLUCANS = ("cellulose", "amylose", "glycogen", "arabinoxylan")
PROTEIN_CHANGES = ("harmful_swap", "harmless_swap", "shortened", "unchanged")

STORE_PANELS = balanced("glucose_stores", tuple(STORES))
TAIL_PANELS = balanced("membrane_tails", tuple(TAILS))
RNASE_PANELS = balanced("rnase_states", RNASE_STATES)
GLUCAN_PANELS = balanced("straw_polymers", GLUCANS)
CHANGE_PANELS = balanced("protein_changes", PROTEIN_CHANGES)
