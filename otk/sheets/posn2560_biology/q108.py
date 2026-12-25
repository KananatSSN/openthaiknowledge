"""Q108: which cross goes with which of Mendel's laws? The monohybrid cross shows the first law,
segregation (ก). The second needs two genes.

Paper problem: ข, a testcross and law 1, can be argued, as a testcross of one gene also shows
segregation. A testcross is a tool rather than the source of a law, so ก is recorded."""

from otk.sets._support.mendel_diagrams import SQUARES

CROSS = {"law 1, F1 by F1": "one_gene",
         "one-gene testcross": "one_gene_test",
         "law 2, F1 by F1": "two_genes",
         "two-gene testcross": "two_gene_test"}
# cross: (genes, is one parent fully recessive?)
FACTS = {name: (len(mother) // 2, father == father.lower()) for name, (mother, father) in SQUARES.items()}


def solve(case="law 1, F1 by F1", parts=("one_gene", "one_gene_test", "two_genes", "two_gene_test")):
    return "ABCD"[parts.index(CROSS[case])]


def check(case="law 1, F1 by F1", parts=("one_gene", "one_gene_test", "two_genes", "two_gene_test")):
    wanted = {"law 1, F1 by F1": lambda f: f == (1, False),
              "one-gene testcross": lambda f: f == (1, True),
              "law 2, F1 by F1": lambda f: f == (2, False),
              "two-gene testcross": lambda f: f == (2, True)}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "law 1, F1 by F1", "parts": ("one_gene", "one_gene_test", "two_genes", "two_gene_test")}
VARIANTS = [{"case": c, "parts": ("two_genes", "one_gene", "two_gene_test", "one_gene_test")}
            for c in CROSS if c != "law 1, F1 by F1"]
ANSWER = solve(**PARAMS)
