"""Q53: which pairs of place and ribosome size are right? Mitochondria 70S and bread
mould 80S (ก). Bacteria, mitochondria and chloroplasts have 70S ribosomes; the
cytoplasm of eukaryotes has 80S."""

SIZE = {"mitochondria": 70, "chloroplast": 70, "cyanobacteria": 70, "e_coli": 70,
        "bread_mould": 80, "yeast": 80, "paramecium": 80, "liver": 80}
# (large, small) subunit, by where the ribosome's genes come from.
SUBUNITS = {"bacterial": (50, 30), "eukaryotic": (60, 40)}
LINEAGE = {"mitochondria": "bacterial", "chloroplast": "bacterial", "cyanobacteria": "bacterial",
           "e_coli": "bacterial", "bread_mould": "eukaryotic", "yeast": "eukaryotic",
           "paramecium": "eukaryotic", "liver": "eukaryotic"}


def solve(places=("mitochondria", "bread_mould")):
    return tuple(SIZE[place] for place in places)


def check(places=("mitochondria", "bread_mould")):
    """Name the whole ribosome from its subunits; S values do not add up."""
    whole = {(50, 30): 70, (60, 40): 80}
    return tuple(whole[SUBUNITS[LINEAGE[place]]] for place in places)


PARAMS = {"places": ("mitochondria", "bread_mould")}
VARIANTS = [{"places": ("cyanobacteria", "chloroplast")}, {"places": ("yeast", "mitochondria")},
            {"places": ("paramecium", "liver")}]
ANSWER = solve(**PARAMS)
