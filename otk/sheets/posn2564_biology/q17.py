"""Q17: pancreatic amylase turns starch into maltose in the duodenum (ก)."""

PICTURE = {
    'amylase': 'starch',
    'maltase': 'maltose',
    'trypsin': 'protein',
    'lipase': 'fat',
}
# step: what turns into what
FACTS = {
    'starch': 'starch to maltose',
    'maltose': 'maltose to glucose',
    'protein': 'protein to short peptides',
    'fat': 'fat to fatty acids and glycerol',
}
WANTED = {
    'amylase': lambda f: f.startswith("starch"),
    'maltase': lambda f: f.startswith("maltose"),
    'trypsin': lambda f: f.startswith("protein"),
    'lipase': lambda f: f.startswith("fat"),
}


def solve(case='amylase', parts=('starch', 'maltose', 'protein', 'fat')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='amylase', parts=('starch', 'maltose', 'protein', 'fat')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Compare each row of the table with where the enzyme is made and works."""
    true = {"starch": ("amylase", "pancreas", "duodenum"), "maltose": ("maltase", "small intestine", "small intestine"),
            "protein": ("trypsin", "pancreas", "duodenum"), "fat": ("lipase", "pancreas", "duodenum")}
    rows = {"ก": ("starch", ("amylase", "pancreas", "duodenum")), "ข": ("maltose", ("maltase", "pancreas", "duodenum")),
            "ค": ("protein", ("trypsin", "gastric gland", "stomach")), "ง": ("fat", ("bile", "gall bladder", "duodenum"))}
    return [mark for mark, (step, row) in rows.items() if true[step] == row]


PARAMS = {"case": 'amylase', "parts": ('starch', 'maltose', 'protein', 'fat')}
VARIANTS = [{"case": c, "parts": ('protein', 'starch', 'fat', 'maltose')} for c in PICTURE if c != 'amylase']
ANSWER = solve(**PARAMS)
