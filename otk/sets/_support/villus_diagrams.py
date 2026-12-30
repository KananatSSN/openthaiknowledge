"""What the gut-tube, villus, food-cutter, balloon-jar, two-meeting and vessel-curve plates show.

Drawn by ``otk.pictures.villus_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

TUBES = {"gullet": "only passes food on", "rumen": "microbes ferment grass", "small": "takes in digested food", "large": "takes water back from waste"}
VILLUS = {"brush": "lactase splits lactose here", "capillary": "takes in glucose and galactose", "lacteal": "takes in fat packets", "droplet": "fat wrapped in bile, still in the gut"}
CUTTERS = {"starch": "enzyme cuts starch into sugar", "protein": "enzyme cuts protein into amino acids", "fat": "bile only breaks a big drop into small ones", "grass": "enzyme from a microbe cuts cellulose"}
#: (height of the rubber sheet, is there a hole in the jar): down draws air into the balloons.
JARS = {"pulled": (-1, False), "pushed": (1, False), "rest": (0, False), "leak": (-1, True)}
#: Size of the body's answer at the first and the second meeting, and days before it rises.
MEETINGS = {"general": (3, 3, 0), "specific": (3, 9, 6), "forgetful": (3, 3, 6), "absent": (0, 0, None)}
#: Along aorta, arteries, arterioles, capillaries, venules, veins, great veins (each to its own scale).
CURVES = {"pressure": (100, 92, 58, 27, 14, 8, 3), "speed": (100, 72, 24, 3, 12, 38, 56), "area": (2, 5, 22, 100, 70, 16, 4), "volume": (12, 24, 9, 18, 40, 100, 30)}

TUBE_PANELS = balanced("work_of_four_tubes", tuple(TUBES))
VILLUS_PLATES = balanced("milk_at_the_villus", tuple(VILLUS))
CUTTER_PANELS = balanced("cutters_of_food", tuple(CUTTERS))
JAR_PANELS = balanced("balloon_jar_lungs", tuple(JARS))
MEETING_PANELS = balanced("two_meetings_with_a_germ", tuple(MEETINGS))
VESSEL_PANELS = balanced("curves_along_the_vessels", tuple(CURVES))
