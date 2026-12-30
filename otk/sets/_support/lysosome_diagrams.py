"""What the inner-digestion, sugar-coat, carrier-count, electron-chain and enzyme-job plates show.

Drawn by ``otk.pictures.lysosome_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

ROUTE = {"golgi": "packs the digesting enzymes", "endosome": "brings in what the cell swallowed", "lysosome": "acid bag where the bits are digested", "mitochondrion": "makes ATP from food"}
COAT = {"nucleus": "keeps the gene for the protein", "rough": "joins the first sugars to the new protein", "golgi": "trims and finishes the sugars", "skin": "shows the finished sugars outside"}
#: From one glucose: (NADH, FADH2, ATP made on the spot).
STAGES = {"glycolysis": (2, 0, 2), "link": (2, 0, 0), "krebs": (6, 2, 2), "ferment": (0, 0, 2)}
CHAIN = {"first": "takes electrons from NADH", "runner": "small iron carrier on the outer face", "oxygen": "takes the electrons last and turns to water", "synthase": "lets protons back and makes ATP"}
JOBS = {"hand": "moves a phosphate from its food to ADP", "spend": "moves a phosphate from ATP to its food", "strip": "takes electrons from its food for NAD", "split": "cuts its food with water"}

ROUTE_PLATES = balanced("inside_digestion_route", tuple(ROUTE))
COAT_PLATES = balanced("sugar_coat_route", tuple(COAT))
STAGE_PANELS = balanced("carriers_by_stage", tuple(STAGES))
CHAIN_PLATES = balanced("electron_chain_members", tuple(CHAIN))
JOB_PANELS = balanced("four_enzyme_jobs", tuple(JOBS))
