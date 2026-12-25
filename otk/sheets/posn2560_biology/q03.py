"""Q3: which statement about cell structures is right? The gap junction one (ง):
it lets ions pass between heart muscle cells, so they beat together. The others
are wrong: a nucleosome is about 11 nm across, prokaryotic flagella have no 9+2
microtubules, and fungal walls are chitin.

The generator asks which numbered junction on a plate does a given job."""

JOBS = {"tight": "seal", "desmosome": "bind cells", "gap": "share ions",
        "hemidesmosome": "bind to matrix"}
# How each is built, recorded separately for the check: does it leave an open
# channel, does it close the gap, is it fixed to filaments, does it join two cells?
BUILD = {"tight": (False, True, False, True), "desmosome": (False, False, True, True),
         "gap": (True, False, False, True), "hemidesmosome": (False, False, True, False)}


def solve(job="share ions", parts=("tight", "desmosome", "gap", "hemidesmosome")):
    return next((i + 1 for i, part in enumerate(parts) if JOBS[part] == job), None)


def check(job="share ions", parts=("tight", "desmosome", "gap", "hemidesmosome")):
    def able(part):
        channel, closes, filaments, two_cells = BUILD[part]
        return {"share ions": channel, "seal": closes, "bind cells": filaments and two_cells,
                "bind to matrix": filaments and not two_cells}[job]
    found = [i + 1 for i, part in enumerate(parts) if able(part)]
    return found[0] if len(found) == 1 else None


PARAMS = {"job": "share ions", "parts": ("tight", "desmosome", "gap", "hemidesmosome")}
VARIANTS = [{"job": "seal", "parts": ("gap", "hemidesmosome", "tight", "desmosome")},
            {"job": "bind cells", "parts": ("gap", "desmosome", "tight", "hemidesmosome")},
            {"job": "bind to matrix", "parts": ("hemidesmosome", "gap", "desmosome", "tight")}]
ANSWER = solve(**PARAMS)
