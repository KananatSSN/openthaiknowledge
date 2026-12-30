"""What the plasmid, tube-copying, light-reaction, Calvin-cycle and sugar plates show.

Drawn by ``otk.pictures.stroma_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

PLASMIDS = {"cut": "an enzyme opens the plasmid", "join": "the new gene is sealed in", "enter": "the plasmid enters a bacterium", "grow": "cells with the plasmid grow on antibiotic"}
#: Copying steps: (degrees Celsius, what happens, what starts the new strand).
COPIES = {"part": (95, "strands come apart", None), "sit": (55, "short primers pair", "DNA"), "build": (72, "polymerase builds strands", "DNA"), "cell": (37, "a cell copies its DNA", "RNA")}
LIGHTS = {"water": "water is split and gives its electrons", "second": "light lifts the electrons again", "carrier": "NADP+ takes the electrons", "atp": "protons flow back and ATP is made"}
#: Calvin cycle: (carbons, what it is).
CYCLE = {"rubp": (5, "takes up carbon dioxide"), "pga": (3, "first thing made from carbon dioxide"), "gal": (3, "first sugar made, leaves the cycle"), "glucose": (6, "built later from two three-carbon sugars")}
SUGARS = {"triose": "three carbons, leaves the chloroplast", "glucose": "one ring, fuel of respiration", "sucrose": "two rings, travels in the sieve tubes", "starch": "long chain, kept as a store"}

PLASMID_PANELS = balanced("plasmid_uses", tuple(PLASMIDS))
COPY_PANELS = balanced("copying_in_a_tube", tuple(COPIES))
LIGHT_PLATES = balanced("water_splitting", tuple(LIGHTS))
CYCLE_PLATES = balanced("calvin_products", tuple(CYCLE))
SUGAR_PANELS = balanced("sugar_in_the_sieve", tuple(SUGARS))
