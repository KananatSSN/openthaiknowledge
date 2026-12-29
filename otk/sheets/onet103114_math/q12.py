"""ข้อ 12 — A must lie inside S, and S must meet B but not lie inside it: only diagram 3.

Each diagram is written as (A inside S, S meets B, S inside B). The answer is the number of the diagram.
``check`` strikes out the diagrams against each statement."""

DIAGRAMS = ((False, True, True), (False, True, False), (True, True, False), (False, False, False),
            (True, False, False))
PARAMS = {'diagrams': DIAGRAMS}
ANSWER = 3
VARIANTS = [{'diagrams': (DIAGRAMS[2], DIAGRAMS[4], DIAGRAMS[1])}, {'diagrams': (DIAGRAMS[0], DIAGRAMS[2])}]


def solve(diagrams=DIAGRAMS):
    return diagrams.index((True, True, False)) + 1


def check(diagrams=DIAGRAMS):
    left = set(range(1, len(diagrams) + 1))
    for i, (all_swim, some_ride, all_ride) in enumerate(diagrams, 1):
        if not all_swim:                         # a ม. 6 student who cannot swim
            left.discard(i)
        if not some_ride or all_ride:            # no swimmer rides, or every swimmer does
            left.discard(i)
    option, = left
    return option
