"""What the early-chick, marked-fish, survival, logistic-growth and salt-lick plates show.

Drawn by ``otk.pictures.streak_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

STREAK = {"groove": "place where cells dive in", "middle": "loose cells spreading between the sheets", "top": "sheet that becomes skin and nerves", "floor": "sheet that lines the gut"}
#: Fish counts: (marked and set free, caught later, marked among those).
CATCHES = {"hundred": (20, 10, 2), "fifty": (20, 10, 4), "many": (30, 10, 2), "seventy": (24, 9, 3)}
#: Survivors of 1000 at a quarter, a half and three quarters of the longest life.
SURVIVAL = {"late": (960, 860, 560), "steady": (178, 32, 6), "early": (12, 6, 3), "stage": (900, 60, 45)}
#: Places on a logistic curve: size as a share of the carrying capacity, in percent.
LOGISTIC = {"start": 6, "half": 50, "slowing": 82, "full": 100}
#: What happened to the carrying capacity: (before, after, fewest animals alive).
LICKS = {"more": (100, 160, 100), "less": (100, 50, 50), "storm": (100, 100, 25), "same": (100, 100, 100)}

STREAK_PLATES = balanced("primitive_streak", tuple(STREAK))
CATCH_PANELS = balanced("mark_and_recapture", tuple(CATCHES))
SURVIVAL_PANELS = balanced("three_survival_curves", tuple(SURVIVAL))
LOGISTIC_PLATES = balanced("logistic_places", tuple(LOGISTIC))
LICK_PANELS = balanced("salt_lick_changes", tuple(LICKS))
