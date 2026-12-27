# Where the bank's PDFs live

For maintainers and their coding agents. Current since 2026-12-25.

## The setup

| Place | What it holds | Used for |
|---|---|---|
| `openthaiknowledge-bank/` (private git repository) | transcripts, digests and notes; for each PDF a 130-byte pointer with its SHA-256 | what you work in |
| Google Drive, `My Drive/openthaiknowledge-bank-lfs/` (private) | all 8,645 PDFs (13.86 GB), at the same paths as in the bank | `bank fetch` and `bank evict` use it first |
| GitHub LFS of the bank repository | the same PDFs | second copy, and the fallback |

On the maintainer's Mac, Google Drive for desktop shows the Drive folder as
ordinary files. They are online-only: each downloads when it is read. The tools
find the folder by themselves. If it is somewhere else, set
`SHEET_BANK_DRIVE=<folder>`; `SHEET_BANK_DRIVE=` (empty) turns Drive off.

**GitHub LFS is over its budget.** On 2026-12-25 it refused uploads; downloads
still worked, but may stop. Do not download the whole bank from it.

## The cycle for one paper

```bash
sheetpipe bank fetch "<bank path or glob>"    # 1. bring in only what this session needs
#                                               2. transcribe / convert / claim / solve, then commit
sheetpipe bank evict "<the same glob>"        # 3. give the disk space back
```

(`sheetpipe` is `PYTHONIOENCODING=utf-8 python -m otk.tools.sheetpipe`, run from
the root of openthaiknowledge.)

- **fetch** copies each PDF from Drive and checks it against the SHA-256 in its
  pointer. A file that is missing in Drive, or differs, comes from GitHub LFS.
- **evict** turns the PDF back into its pointer. It does so only after reading
  the Drive copy back and finding the same content; failing that, GitHub LFS must
  have the file. Otherwise the file is kept and listed as `! kept … : reason`.
- Both commands leave the Drive files online-only, so nothing is stored twice.
  `git status` in the bank stays clean after each.

## Rules

- **Never delete, move or rename anything in the Drive folder.** On the Mac that
  changes the files in Drive itself. To free disk space use `bank evict`, or
  "Remove Download" in Finder.
- **Do not remove the GitHub LFS copies** without the maintainer's explicit
  agreement. They are the only other complete copy.
- Do not share the Drive folder or its links: the sources are private.
- Do not run anything that reads every file in the Drive folder (`grep -r`,
  checksums of all files): it downloads all 13.86 GB, and the Mac has less than
  30 GB free.
- Report kept files to the maintainer; do not force them out.

## Adding a new PDF

1. Put it in the bank at its canonical path, run `sheetpipe bank scan`, and
   commit it in the bank repository as before.
2. Copy it to the same path in the Drive folder. The tools do not do this step.
3. Pushing the bank commit uploads the PDF to GitHub LFS, which will probably be
   refused while the budget is exceeded. If so, tell the maintainer; do not work
   around it by committing the PDF outside LFS.

Transcripts and digests are ordinary git files, so pushing those is unaffected.

## When something goes wrong

| Message | Meaning |
|---|---|
| `not fetched: …` | the bank has only the pointer; run the `bank fetch` it prints |
| `not in the Drive folder; trying Git LFS` | the file is missing in Drive, or Drive is not running |
| `the Drive copy differs from the committed version` | someone changed one of the two; the bank file was left alone. Tell the maintainer |
| `Drive could not be read` | check that Google Drive is running and online |
| `no copy in Drive, and GitHub LFS refused it` | the only sure copy is the local one; it was kept |

## What was checked

On 2026-12-25 every PDF was compared with its SHA-256 after copying. After the
local copies were removed, 100 random files were read back from Google and all
matched. The code is `drive_root`, `fetch_from_drive` and `evict` in
`otk/tools/sheetpipe/bank.py`; `test_drive_copy_serves_fetch_and_evict_without_lfs`
runs the round trip with GitHub LFS refusing everything.
