"""ข้อ 2.9 — in triangle DGF the angle at F is 146°, so ∠GFC = 34°; the equal marked angles and the parallels make triangle EHB repeat
the angles of the triangle at F, so ∠EBH = 34°.

The answer is ∠EBH. The figure is read as the transcript describes it. ``check`` sums the angles in the other triangle."""

PARAMS = {'dgf': 16, 'fdg': 18}
ANSWER = 34
VARIANTS = [{'dgf': 20}, {'fdg': 30}, {'dgf': 25, 'fdg': 25}]
NOTE = 'The figure is read as the transcript describes it.'


def solve(dgf=16, fdg=18):
    return 180 - (180 - dgf - fdg)


def check(dgf=16, fdg=18):
    gfd = 180 - dgf - fdg
    gfc = 180 - gfd
    theta_phi = 180 - gfc                  # the other two angles of the triangle at F
    return 180 - theta_phi
