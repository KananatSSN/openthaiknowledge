"""ข้อ 4 — One square of side 4, two of side 3 and two of side 2.

``check`` tries to fill the paper with fewer and fewer squares; s is the size."""
PARAMS = {'s': (7, 6)}
ANSWER = 5
VARIANTS = [{'s': (6, 4)}]


def solve(s=(7, 6)):
    w, h = s
    best = {}


    def fill(line):
        # line holds the filled height of every column
        low = min(line)
        if low == h:
            return 0
        if line not in best:
            i, result = line.index(low), w * h
            for a in range(1, min(w - i, h - low) + 1):
                if set(line[i:i + a]) != {low}:
                    break
                result = min(result, 1 + fill(line[:i] + (low + a,) * a + line[i + a:]))
            best[line] = result
        return best[line]


    return fill((0,) * w)


def check(s=(7, 6)):
    w, h = s


    def cover(free, pieces):
        if not free:
            return True
        if pieces == 0:
            return False
        y, x = min(free)
        for a in range(1, min(w, h) + 1):
            square = {(y + i, x + j) for i in range(a) for j in range(a)}
            if not square <= free:
                break
            if cover(free - square, pieces - 1):
                return True
        return False


    return next(n for n in range(1, w * h + 1) if cover({(y, x) for y in range(h) for x in range(w)}, n))

