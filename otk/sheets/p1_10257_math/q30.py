"""ข้อ 30 — A = 16 (steps of 3), B = 17 (steps 1, 2, 3, 4, then 5), C = 31 (steps 2, 4, 6, 8, then 10): A + B + C = 64.

Each sequence's differences form an arithmetic sequence (constant for the first). The answer is the sum of the next terms. ``check`` extends each sequence by building its difference table."""

PARAMS = {'seqs': [[1, 4, 7, 10, 13], [2, 3, 5, 8, 12], [1, 3, 7, 13, 21]]}
ANSWER = 64
VARIANTS = [{'seqs': [[1, 4, 7, 10, 13], [2, 3, 5, 8, 12], [1, 2, 4, 7, 11]]}, {'seqs': [[5, 10, 15, 20, 25], [1, 2, 4, 7, 11]]}, {'seqs': [[2, 4, 6, 8, 10], [0, 1, 3, 6, 10], [3, 3, 3, 3, 3]]}]


def solve(seqs=[[1, 4, 7, 10, 13], [2, 3, 5, 8, 12], [1, 3, 7, 13, 21]]):
    total = 0
    for s in seqs:
        d = [s[i + 1] - s[i] for i in range(len(s) - 1)]
        dd = d[1] - d[0]
        assert all(d[i + 1] - d[i] == dd for i in range(len(d) - 1))
        total += s[-1] + d[-1] + dd
    return total


def check(seqs=[[1, 4, 7, 10, 13], [2, 3, 5, 8, 12], [1, 3, 7, 13, 21]]):
    total = 0
    for s in seqs:
        rows = [list(s)]
        while len(set(rows[-1])) > 1:
            rows.append([rows[-1][i + 1] - rows[-1][i] for i in range(len(rows[-1]) - 1)])
        nxt = rows[-1][-1]
        for row in reversed(rows[:-1]):
            nxt = row[-1] + nxt
        total += nxt
    return total
