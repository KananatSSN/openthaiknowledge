"""Q35: where do PET-eating bacteria come from? Lamarck: plastic makes each cell gain the enzyme and pass it on.
Darwin: cells that already had it survive and breed more (ง)."""

#: Ten cells at three times: (cells that digest PET, cells that cannot, dead cells).
PET_STORIES = {
    "darwin": ((2, 8, 0), (2, 0, 8), (10, 0, 0)),
    "lamarck": ((0, 10, 0), (10, 0, 0), (10, 0, 0)),
    "no_variant": ((0, 10, 0), (0, 0, 10), (0, 0, 0)),
    "no_plastic": ((2, 8, 0), (2, 8, 0), (2, 8, 0)),
}
PICTURE = {"Darwin": "darwin", "Lamarck": "lamarck", "nothing to select": "no_variant", "no selection": "no_plastic"}


def solve(case='Darwin', parts=('darwin', 'lamarck', 'no_variant', 'no_plastic')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case="Darwin", parts=('darwin', 'lamarck', 'no_variant', 'no_plastic')):
    """Read the counts only: was the trait there before, did cells die, and what was left?"""
    def fits(part):
        before, during, after = PET_STORIES[part]
        had, died, gained = before[0] > 0, during[2] > 0, during[0] > before[0]
        return {"Darwin": had and died and not gained and after[0] > before[0],
                "Lamarck": not had and gained and not died,
                "nothing to select": not had and died and sum(after) == 0,
                "no selection": before == during == after}[case]
    found = [mark for mark, part in zip("ABCD", parts) if fits(part)]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'Darwin', "parts": ('darwin', 'lamarck', 'no_variant', 'no_plastic')}
VARIANTS = [{"case": c, "parts": ('no_variant', 'darwin', 'no_plastic', 'lamarck')} for c in PICTURE if c != 'Darwin']
ANSWER = solve(**PARAMS)
