"""ข้อ 22 — (4·2 + 3)·3 routes pass through C and 1 goes straight to D: 34.

Roads read from the figure: A→B 4, B→C 2, A→C 3, C→D 3, A→D 1. ``check`` walks every road."""

PARAMS = {'ab': 4, 'bc': 2, 'ac': 3, 'cd': 3, 'ad': 1}
ANSWER = 34
VARIANTS = [{'ab': 3}, {'ac': 0, 'ad': 2}, {'bc': 5, 'cd': 2}]


def solve(ab=4, bc=2, ac=3, cd=3, ad=1):
    return (ab * bc + ac) * cd + ad


def check(ab=4, bc=2, ac=3, cd=3, ad=1):
    roads = ['AB'] * ab + ['BC'] * bc + ['AC'] * ac + ['CD'] * cd + ['AD'] * ad

    def walks(at):
        return 1 if at == 'D' else sum(walks(r[1]) for r in roads if r[0] == at)

    return walks('A')
