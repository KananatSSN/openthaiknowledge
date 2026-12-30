"""What the potted-plant, pore-day and sugar-spot plates show.

Drawn by ``otk.pictures.guttation_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Potted plants: (pores open, soil wet, what is seen).
POTS = {"weeping": (False, True, "drops along the leaf edges"), "steaming": (True, True, "vapour leaves the leaves"), "drooping": (True, False, "leaves hang down"), "waiting": (False, False, "nothing leaves the leaves")}
#: Hours at which the pores stand open, for each lighting plan.
PORE_DAYS = {"sun": ((6, 18),), "turned": ((0, 6), (18, 24)), "dark": (), "noon": ((6, 11), (14, 18))}
#: Sugars found in each juice.
JUICES = {"phloem": ("sucrose",), "fruit": ("sucrose", "glucose", "fructose"), "barley": ("maltose", "glucose"), "xylem": ()}

POT_PANELS = balanced("four_potted_plants", tuple(POTS))
PORE_DAY_PANELS = balanced("pore_width_through_the_day", tuple(PORE_DAYS))
JUICE_PANELS = balanced("sugar_spots_on_paper", tuple(JUICES))
