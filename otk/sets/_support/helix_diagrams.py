"""What the rabbit-allele, DNA-piece, codon, DNA-enzyme and PCR-tube plates show.

Drawn by ``otk.pictures.helix_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Groups of rabbits: (kinds of allele in the group, most kinds in one rabbit, copies in each rabbit).
RABBITS = {"many": (4, 2, 2), "couple": (2, 2, 2), "single": (1, 1, 2), "triple": (3, 3, 3)}
STRAND = {"sugar": "deoxyribose, joins the phosphate and the base", "phosphate": "links one sugar to the next", "two_ring": "base with two rings, A or G", "one_ring": "base with one ring, T or C"}
#: Codons: (codons shown, amino acid or None, what they do).
CODONS = {"begin": (("AUG",), "Met", "starts the chain"), "end": (("UAA",), None, "stops the chain"), "twins": (("GCU", "GCA"), "Ala", "two codons for one amino acid"), "only": (("UGG",), "Trp", "the only codon of its amino acid")}
ENZYMES = {"cut": "cuts both strands at a set word", "join": "seals the gap between two pieces", "unzip": "pulls the two strands apart", "copy": "adds new nucleotides along a strand"}
#: Tubes for PCR: (template, primers, heat-proof polymerase, kind of nucleotide).
TUBES = {"full": (True, True, True, "DNA"), "no_primer": (True, False, True, "DNA"), "no_enzyme": (True, True, False, "DNA"), "wrong_letters": (True, True, True, "RNA")}

RABBIT_PANELS = balanced("rabbits_and_their_alleles", tuple(RABBITS))
STRAND_PLATES = balanced("short_piece_of_dna", tuple(STRAND))
CODON_PANELS = balanced("codons_and_what_they_say", tuple(CODONS))
ENZYME_PANELS = balanced("enzymes_on_a_piece_of_dna", tuple(ENZYMES))
TUBE_PANELS = balanced("four_tubes_for_copying_dna", tuple(TUBES))
