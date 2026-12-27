"""Q113: what are multiple alleles? A gene with more than two alleles in the population (ข). One
diploid individual still holds at most two of them."""

from otk.sets._support.inheritance_diagrams import POPULATIONS

POPULATION = {"multiple alleles": "three_alleles",
              "two alleles": "two_alleles",
              "polygenes": "three_genes",
              "no variation": "one_allele"}
# population: (genes that control the trait, most alleles any one gene has)
FACTS = {name: (len(animals[0]), max(len(set("".join(gene))) for gene in zip(*animals)))
         for name, animals in POPULATIONS.items()}


def solve(case="multiple alleles", parts=("three_alleles", "two_alleles", "three_genes", "one_allele")):
    return "ABCD"[parts.index(POPULATION[case])]


def check(case="multiple alleles", parts=("three_alleles", "two_alleles", "three_genes", "one_allele")):
    wanted = {"multiple alleles": lambda f: f[1] > 2,
              "two alleles": lambda f: f == (1, 2),
              "polygenes": lambda f: f[0] > 1,
              "no variation": lambda f: f == (1, 1)}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "multiple alleles", "parts": ("three_alleles", "two_alleles", "three_genes", "one_allele")}
VARIANTS = [{"case": c, "parts": ("three_genes", "three_alleles", "one_allele", "two_alleles")}
            for c in POPULATION if c != "multiple alleles"]
ANSWER = solve(**PARAMS)
