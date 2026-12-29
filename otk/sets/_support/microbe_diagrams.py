"""What the papilla, receptor, tiny-agent, protist and fungus plates show.

Drawn by ``otk.pictures.microbe_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Bumps on the tongue: (has taste buds, where they sit).
PAPILLAE = {"filiform": (False, "none"), "fungiform": (True, "top"), "vallate": (True, "moat"), "foliate": (True, "folds")}
#: Receptors: what sets them off.
TRIGGERS = {"hair_cell": "bending", "free_ending": "injury", "taste_cell": "molecules", "rod": "light"}
#: Agents: (nucleic acid, protein, is a cell).
AGENTS = {"virus": (True, True, False), "bacterium": (True, True, True), "viroid": (True, False, False), "prion": (False, True, False)}
#: Protists: what marks each one.
PROTISTS = {"euglena": "chloroplast", "giardia": "two nuclei, no mitochondria", "paramecium": "cilia", "diatom": "glass case"}
FUNGI = {"yeast": "single budding cells", "mould": "threads", "chytrid": "swimming spores", "mycorrhiza": "threads round a root"}

PAPILLA_PANELS = balanced("taste_papillae", tuple(PAPILLAE))
TRIGGER_PANELS = balanced("receptor_triggers", tuple(TRIGGERS))
AGENT_PANELS = balanced("tiny_agents", tuple(AGENTS))
PROTIST_PANELS = balanced("protist_cells", tuple(PROTISTS))
FUNGUS_PANELS = balanced("fungus_forms", tuple(FUNGI))
