"""The four printed polar graphs of ข้อ 1.8–1.10, as signatures in buu73237 ``_polar`` form (lobes, tips on an axis, greatest
extent): (ก) a circle left of the origin, (ข) an eight-petal rose, (ค) a limaçon with its large loop on the left and a small inner
loop on the right, (ง) a limaçon with its large loop on the right and a small inner loop on the left.
"""

from otk.sheets.buu73237_math._polar import signature, signature_numeric

GRAPHS = {"ก": (1, 1, "-x"), "ข": (8, 0, "all"), "ค": (2, 2, "-x"), "ง": (2, 2, "+x")}


def match(opt, numeric=False):
    sig = (signature_numeric if numeric else signature)(tuple(opt))
    found = [k for k, g in GRAPHS.items() if g == sig]
    return found[0] if found else None
