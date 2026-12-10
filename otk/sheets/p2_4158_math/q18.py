"""ข้อ 18 — the shapes repeat diamond, triangle, oval, so after the second oval comes a diamond (option 1).

The answer is the next shape of a repeating pattern. ``check`` finds the shortest repeating block and continues it."""

PARAMS = {'seq': ['เพชร', 'สามเหลี่ยม', 'วงรี', 'เพชร', 'สามเหลี่ยม', 'วงรี']}
ANSWER = "เพชร"
VARIANTS = [{'seq': ['เพชร', 'สามเหลี่ยม', 'วงรี', 'เพชร', 'สามเหลี่ยม']}, {'seq': ['วงรี', 'เพชร', 'วงรี', 'เพชร', 'วงรี']}, {'seq': ['สามเหลี่ยม', 'สามเหลี่ยม', 'วงรี', 'สามเหลี่ยม', 'สามเหลี่ยม', 'วงรี', 'สามเหลี่ยม']}]


def solve(seq=['เพชร', 'สามเหลี่ยม', 'วงรี', 'เพชร', 'สามเหลี่ยม', 'วงรี']):
    for p in range(1, len(seq)):
        if all(seq[i] == seq[i % p] for i in range(len(seq))):
            return seq[len(seq) % p]
    return None


def check(seq=['เพชร', 'สามเหลี่ยม', 'วงรี', 'เพชร', 'สามเหลี่ยม', 'วงรี']):
    p = next(p for p in range(1, len(seq) + 1) if seq[p:] == seq[:-p] or p == len(seq))
    return seq[len(seq) - p]
