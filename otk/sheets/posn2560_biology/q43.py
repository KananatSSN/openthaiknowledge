"""Q43: a fault in a mammal embryo's hindbrain would affect the medulla oblongata (ก);
the cerebrum, hypothalamus and thalamus all come from the forebrain.

The generator numbers the swellings of the neural tube."""

FROM = {"cerebrum": "forebrain", "thalamus": "forebrain", "hypothalamus": "forebrain",
        "optic lobe": "midbrain", "cerebellum": "hindbrain", "pons": "hindbrain",
        "medulla": "hindbrain"}
# The five later vesicles, front to back: what each makes and where it came from.
LATER = (("telencephalon", ("cerebrum",), "forebrain"),
         ("diencephalon", ("thalamus", "hypothalamus"), "forebrain"),
         ("mesencephalon", ("optic lobe",), "midbrain"),
         ("metencephalon", ("cerebellum", "pons"), "hindbrain"),
         ("myelencephalon", ("medulla",), "hindbrain"))


def solve(adult="medulla", parts=("forebrain", "midbrain", "hindbrain", "spinal_cord")):
    return parts.index(FROM[adult]) + 1


def check(adult="medulla", parts=("forebrain", "midbrain", "hindbrain", "spinal_cord")):
    origin = [first for _, makes, first in LATER if adult in makes]
    return parts.index(origin[0]) + 1 if len(origin) == 1 else None


PARAMS = {"adult": "medulla", "parts": ("forebrain", "midbrain", "hindbrain", "spinal_cord")}
VARIANTS = [{"adult": "thalamus", "parts": ("spinal_cord", "forebrain", "midbrain", "hindbrain")},
            {"adult": "optic lobe", "parts": ("hindbrain", "forebrain", "spinal_cord", "midbrain")},
            {"adult": "cerebellum", "parts": ("midbrain", "hindbrain", "forebrain", "spinal_cord")}]
ANSWER = solve(**PARAMS)
