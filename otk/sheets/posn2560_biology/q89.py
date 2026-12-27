"""Q89: where are the male and female sex hormones made? Leydig cells and the Graafian follicle
(ค). The seminiferous tubule makes sperm, and an egg cell makes no sex hormone."""

PART = {"testosterone": "leydig",
        "estrogen": "granulosa",
        "makes sperm": "spermatocyte",
        "female gamete": "oocyte"}
# part: (organ, in the line that makes gametes?)
FACTS = {"leydig": ("testis", False), "spermatocyte": ("testis", True), "granulosa": ("ovary", False),
         "oocyte": ("ovary", True)}


def solve(case="testosterone", parts=("leydig", "spermatocyte", "granulosa", "oocyte")):
    return parts.index(PART[case]) + 1


def check(case="testosterone", parts=("leydig", "spermatocyte", "granulosa", "oocyte")):
    wanted = {"testosterone": lambda f: f == ("testis", False),
              "estrogen": lambda f: f == ("ovary", False),
              "makes sperm": lambda f: f == ("testis", True),
              "female gamete": lambda f: f == ("ovary", True)}[case]
    found = [mark for mark, part in enumerate(parts, 1) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "testosterone", "parts": ("leydig", "spermatocyte", "granulosa", "oocyte")}
VARIANTS = [{"case": c, "parts": ("granulosa", "leydig", "oocyte", "spermatocyte")}
            for c in PART if c != "testosterone"]
ANSWER = solve(**PARAMS)
