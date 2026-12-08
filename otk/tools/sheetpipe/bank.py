"""The sheet bank index — what is in ``openthaiknowledge-bank/`` and how far each file got.

The bank is a folder people drop sheets into. This module keeps one record per
file in ``otk/sheets/bank.json`` so the answer to "what is left to digest?" is
a command (``sheetpipe bank status``) rather than a pile of per-folder handoff
notes.

A record has two kinds of field, and a rescan treats them differently:

* **mechanical** — ``kind``, ``sha256``, ``size`` and the PDF probe (``pages``,
  ``text_chars``, ``layout``, ``glyph_damage``). Recomputed whenever the file's
  hash changes.
* **owned** — ``sheet_id``, ``stage``, ``note``. Written by a person or an agent
  (``sheetpipe bank set``) or derived from a digested sheet's ``sheet.json``.
  A rescan never erases them; if the file changed under a record that had
  progressed, the record is flagged ``stale`` instead.

The PDFs themselves are gitignored, so a worktree or CI box usually has only the
tracked ``.md``/``.py`` bank files. The index is therefore committed, and a scan
never drops a record just because its file is absent here — ``bank prune`` does
that, explicitly.
"""

from __future__ import annotations

import fnmatch
import hashlib
import json
import os
import re
from collections import Counter
from dataclasses import asdict, dataclass, fields
from pathlib import Path

from .spec import SHEETS_ROOT, load_sheet, sheet_ids

BANK_FILE = SHEETS_ROOT / "bank.json"
REPO_ROOT = SHEETS_ROOT.parents[1]
DEFAULT_ROOT = REPO_ROOT / "openthaiknowledge-bank"
#: The maintainers' private source bank. A contributor's own ``openthaiknowledge-bank/``
#: folder (their papers under ``contrib/<name>/``) is not a clone of it.
PRIVATE_BANK = "openthaiknowledge-bank"

#: Pipeline stages in order. ``ignored`` is off the ladder: a file the bank
#: holds but that nothing should be built from (a schedule, an archive).
STAGES = ("new", "converted", "extracted", "planned", "generated", "green",
          "ignored")

KIND_BY_SUFFIX = {".pdf": "exam", ".md": "notes", ".py": "fact-data"}

# Files that are bookkeeping about the bank, not sheets in it.
_SKIP_NAMES = {"HANDOFF.md", "README.md"}

# ``[กสพท คณิต1 (มี.ค. 2567/1)]``, ``[O-NET 62/14]``, ``[A-level 2 (…)]`` — the
# exam a question came from. Needs letters *and* a two-digit number, so an
# interval like ``[−1, 2]`` is not one.
SOURCE_TAG = re.compile(
    r"\[(?=[^\]\n]*[A-Za-zก-ฮ]{2})(?=[^\]\n]*\d{2})[^\]\n]{4,60}\]")

# "PARTIAL 66/75: ..." in a note: 66 of the paper's 75 questions are digested.
PARTIAL_NOTE = re.compile(r"PARTIAL (\d+)/(\d+):")

# A page with less text than this is a scan (or pure artwork) to the probe.
MIN_CHARS_PER_PAGE = 100


@dataclass
class BankEntry:
    path: str                        # bank-relative POSIX path — the record's key
    kind: str                        # exam | notes | fact-data | other
    sha256: str = ""                 # first 16 hex digits of the content hash
    size: int = 0
    pages: int = 0                   # PDF probe — 0 for non-PDFs
    text_chars: int = 0
    layout: str = ""                 # numbered | choice-block | book | scan | no-text | unknown
    glyph_damage: int = 0            # fontfix.raw_damage of the raw text layer
    duplicate_of: str = ""           # an earlier path with the same content
    scan_pages: int = 0              # pages with no text layer, only an image
    items: int = 0                   # questions in the digest (sheetpipe convert)
    sheet_id: str = ""               # owned: package under otk/sheets/
    stage: str = "new"               # owned: one of STAGES
    note: str = ""                   # owned: free text
    answer_key: str = ""             # owned: bank path of a separate answer-key file
    stale: bool = False              # file changed after it had progressed

    @property
    def folder(self) -> str:
        return self.path.split("/", 1)[0] if "/" in self.path else "."

    @property
    def partial(self) -> bool:
        """The note says only part of the paper is digested.

        Notes say so as "PARTIAL n/m: ..." (n of m questions) or "PARTIAL PAPER:
        ...". Such a sheet stays ``converted`` however green its digested items
        are: the remaining questions have no digest, so nothing counts them as
        missing. "PARTIAL m/m" is a finished paper.
        """
        m = PARTIAL_NOTE.match(self.note)
        if m:
            return int(m.group(1)) < int(m.group(2))
        return self.note.startswith("PARTIAL")


OWNED = ("sheet_id", "stage", "note", "answer_key")


# ── Probing ──────────────────────────────────────────────────────────────────

def file_hash(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()[:16]


def guess_layout(pages: list[str]) -> str:
    """How the sheet's questions are delimited — which splitter stage 2 needs.

    ``choice-block`` wins over ``numbered``: a choice-block sheet's choices are
    themselves ``1.``–``5.`` runs, which the running-number reading would take
    for five-question exams.
    """
    from .extract import split_items

    if not pages or sum(len(p.strip()) for p in pages) < MIN_CHARS_PER_PAGE * len(pages):
        return "no-text"
    text = "\n".join(pages)
    if len(SOURCE_TAG.findall(text)) >= 2:
        return "choice-block"
    if len(split_items(pages)) >= 5:
        return "numbered"
    return "unknown"


def probe_pdf(path: Path) -> dict:
    """Probe the *raw* text layer: ``glyph_damage`` is what extraction repairs."""
    from .extract import _fitz
    from .fontfix import raw_damage

    from .ocr import is_scan

    with _fitz().open(str(path)) as doc:
        pages = [p.get_text() for p in doc]
        scans = sum(is_scan(p) for p in doc)
    layout = guess_layout(pages)
    if layout != "no-text" and scans * 2 >= len(pages):
        layout = "scan"                  # mostly photographed pages, text on a few
    elif any("สารบัญ" in p for p in pages[:3]):
        layout = "book"                  # a lecture book: contents, notes, examples
    return {"pages": len(pages),
            "text_chars": sum(len(p.strip()) for p in pages),
            "layout": layout,
            "scan_pages": scans,
            "glyph_damage": raw_damage("\n".join(pages))}


def kind_of(path: Path) -> str:
    return KIND_BY_SUFFIX.get(path.suffix.lower(), "other")


LFS_POINTER = b"version https://git-lfs"


def is_lfs_pointer(path: Path) -> bool:
    """A Git LFS pointer standing in for a file whose content was not fetched.

    Bank PDFs live in LFS, and CI checks out without it, so a PDF path can hold
    a 130-byte pointer instead of a PDF. Treat that as "not present here".
    """
    try:
        with path.open("rb") as fh:
            return fh.read(len(LFS_POINTER)) == LFS_POINTER
    except OSError:
        return False


def present(path: Path) -> bool:
    """Is the real content of ``path`` on this machine?"""
    return path.is_file() and not is_lfs_pointer(path)


def bank_files(root: Path) -> list[Path]:
    """Every sheet file under ``root``, skipping hidden entries, bookkeeping,
    and LFS pointers whose content has not been fetched."""
    out = []
    for p in sorted(root.rglob("*")):
        rel = p.relative_to(root)
        if (p.is_file() and not p.is_symlink() and p.name not in _SKIP_NAMES
                and not any(part.startswith((".", "_")) for part in rel.parts)
                and not is_lfs_pointer(p)):
            out.append(p)
    return out


# ── The index ────────────────────────────────────────────────────────────────

def has_private_bank(root: Path = DEFAULT_ROOT) -> bool:
    """True when ``root`` is a clone of the private source bank.

    Only then do the bank's digests and transcripts exist, and only then may
    ``bank prune`` drop records whose files are missing.
    """
    config = root / ".git" / "config"
    try:
        return PRIVATE_BANK in config.read_text("utf-8")
    except OSError:
        return False


def default_root() -> Path:
    return Path(os.environ.get("SHEET_BANK") or DEFAULT_ROOT)


def load_bank(path: Path = BANK_FILE) -> dict[str, BankEntry]:
    if not path.is_file():
        return {}
    raw = json.loads(path.read_text("utf-8"))
    known = {f.name for f in fields(BankEntry)}
    return {e["path"]: BankEntry(**{k: v for k, v in e.items() if k in known})
            for e in raw.get("entries", [])}


def save_bank(bank: dict[str, BankEntry], path: Path = BANK_FILE) -> None:
    # Only non-default fields are written, so a record stays one short line of
    # diff when a single field moves.
    blank = {f.name: f.default for f in fields(BankEntry)}
    entries = [{k: v for k, v in asdict(e).items()
                if k in ("path", "kind") or v != blank[k]}
               for _, e in sorted(bank.items())]
    path.write_text(json.dumps({"entries": entries}, ensure_ascii=False,
                               indent=1) + "\n", encoding="utf-8", newline="\n")


def scan(root: Path, bank: dict[str, BankEntry] | None = None,
         probe=probe_pdf, reprobe: bool = False) -> tuple[dict[str, BankEntry], Counter]:
    """Bring ``bank`` up to date with the files under ``root``.

    Returns the new bank and a tally of what happened (``added``, ``changed``,
    ``unchanged``, ``absent``). Records whose file is not under ``root`` are
    kept untouched and counted as ``absent``. ``reprobe`` refreshes the
    mechanical fields of unchanged files too, which you need after the probe
    itself changes. It does not mark them stale.
    """
    bank = dict(bank or {})
    tally: Counter = Counter()
    seen: set[str] = set()
    for f in bank_files(root):
        key = f.relative_to(root).as_posix()
        seen.add(key)
        digest = file_hash(f)
        old = bank.get(key)
        same = bool(old) and old.sha256 == digest
        if same and not reprobe:
            tally["unchanged"] += 1
            continue
        entry = BankEntry(path=key, kind=kind_of(f), sha256=digest,
                          size=f.stat().st_size)
        if entry.kind == "exam":
            for k, v in probe(f).items():
                setattr(entry, k, v)
        if entry.kind == "other":
            entry.stage = "ignored"
        if old:
            for k in OWNED:
                setattr(entry, k, getattr(old, k))
            if same:
                entry.stale = old.stale
                tally["unchanged"] += 1
            else:
                entry.stale = old.stage not in ("new", "ignored")
                tally["changed"] += 1
        else:
            tally["added"] += 1
        bank[key] = entry
    tally["absent"] = len(set(bank) - seen)
    mark_duplicates(bank)
    return bank, tally


def mark_duplicates(bank: dict[str, BankEntry]) -> None:
    """Point every later copy of the same content at the first path holding it."""
    first: dict[str, str] = {}
    for key in sorted(bank):
        e = bank[key]
        e.duplicate_of = first.setdefault(e.sha256, key) if e.sha256 else ""
        if e.duplicate_of == key:
            e.duplicate_of = ""


def _bank_key(source_pdf: str) -> str:
    """``sheet.json``'s ``source_pdf`` (repo-relative) as a bank key."""
    p = source_pdf.replace("\\", "/")
    prefix = DEFAULT_ROOT.name + "/"
    return p[len(prefix):] if p.startswith(prefix) else p


def sheet_stage(sheet_id: str) -> str:
    """Where a digested sheet stands, from its own solvers."""
    from .verify import verify_sheet

    results = verify_sheet(load_sheet(sheet_id))
    if results and all(r.ok for r in results):
        return "green"
    return "generated" if any(r.ok for r in results) else "extracted"


def link_digested(bank: dict[str, BankEntry], stage_of=sheet_stage) -> list[str]:
    """Attach every ``otk/sheets/<id>/`` to the bank record of its source PDF.

    Returns the sheet ids whose source is not in the bank — a renamed or moved
    PDF, which someone has to reconcile by hand.
    """
    unmatched = []
    for sid in sheet_ids():
        key = _bank_key(load_sheet(sid).source_pdf)
        if key not in bank:
            unmatched.append(sid)
            continue
        stage = stage_of(sid)
        # A byte-identical copy elsewhere in the bank is the same sheet, digested.
        for entry in bank.values():
            if entry.path == key or entry.duplicate_of == key:
                # A partly digested paper stays converted until it is finished.
                entry.sheet_id, entry.stale = sid, False
                entry.stage = "converted" if entry.partial else stage
    return unmatched


def select(bank: dict[str, BankEntry], pattern: str) -> list[BankEntry]:
    """Match canonical paths, falling back to on-disk compatibility aliases."""
    if pattern in bank:
        return [bank[pattern]]
    matches = [e for k, e in sorted(bank.items()) if fnmatch.fnmatchcase(k, pattern)]
    if matches:
        return matches
    root = default_root().resolve()
    keys: set[str] = set()
    if Path(pattern).is_absolute() or ".." in Path(pattern).parts:
        return []
    for path in root.glob(pattern):
        try:
            key = path.resolve().relative_to(root).as_posix()
        except ValueError:
            continue
        if key in bank:
            keys.add(key)
        elif path.is_dir():
            keys.update(k for k in bank if k.startswith(key + "/"))
    return [bank[k] for k in sorted(keys)]


def set_fields(entries: list[BankEntry], *, sheet_id: str | None = None,
               stage: str | None = None, note: str | None = None,
               answer_key: str | None = None) -> None:
    if stage is not None and stage not in STAGES:
        raise ValueError(f"unknown stage {stage!r}; one of {', '.join(STAGES)}")
    for e in entries:
        if sheet_id is not None:
            e.sheet_id = sheet_id
        if stage is not None:
            e.stage = stage
            e.stale = False
        if note is not None:
            e.note = note
        if answer_key is not None:
            e.answer_key = answer_key


def status_table(bank: dict[str, BankEntry]) -> str:
    """One row per top-level folder: counts by kind, layout and stage."""
    cols = [s for s in STAGES]
    rows: dict[str, Counter] = {}
    for e in bank.values():
        c = rows.setdefault(e.folder, Counter())
        c["files"] += 1
        c[e.kind] += 1
        c[e.stage] += 1
        if e.layout:
            c["L:" + e.layout] += 1
        c["stale"] += e.stale
        c["dup"] += bool(e.duplicate_of)
        c["items"] += e.items
        c["damaged"] += e.glyph_damage > 0

    head = ["folder", "files", "exam", "notes", "data"] + list(cols) + [
        "numbered", "choice", "book", "scan", "no-text", "items", "damaged", "dup", "stale"]
    keys = ["files", "exam", "notes", "fact-data"] + cols + [
        "L:numbered", "L:choice-block", "L:book", "L:scan", "L:no-text", "items", "damaged", "dup", "stale"]
    total: Counter = sum(rows.values(), Counter())
    lines = [[name] + [str(c[k] or "") for k in keys]
             for name, c in sorted(rows.items())]
    lines.append(["TOTAL"] + [str(total[k] or "") for k in keys])
    widths = [max(len(r[i]) for r in [head] + lines) for i in range(len(head))]
    fmt = lambda r: "  ".join(v.ljust(w) if i == 0 else v.rjust(w)
                              for i, (v, w) in enumerate(zip(r, widths)))
    return "\n".join([fmt(head)] + [fmt(r) for r in lines])


# ── Freeing disk space after a digest ───────────────────────────────────────

def _git(root: Path, *args: str, check: bool = True):
    import subprocess
    return subprocess.run(["git", *args], cwd=root, capture_output=True, check=check)


def _pointer_oid(pointer: bytes) -> str | None:
    m = re.search(rb"^oid sha256:([0-9a-f]{64})$", pointer, re.M)
    return m.group(1).decode() if m else None


def evict(root: Path, paths: list[str], *, dry_run: bool = False,
          remote: str = "origin") -> tuple[list[str], list[tuple[str, str]]]:
    """Give back the disk space of fetched bank PDFs once they are digested.

    Each file goes back to the LFS pointer git has committed for it (as if it
    had never been fetched), and its copy in the LFS object store and any page
    renders from ``transcript pages --render`` are deleted. ``bank fetch``
    brings it back.

    A file is only evicted when it is safe to:

    * its content is exactly the version in git's index (a new or edited PDF is
      skipped: it may exist nowhere else), and
    * the LFS object is on ``remote``: ``git lfs push --object-id`` uploads it
      first if it is missing there, and nothing is deleted if that fails.

    Returns (evicted paths, [(skipped path, reason)]).
    """
    import shutil
    import tempfile

    todo: list[tuple[str, str, bytes]] = []
    skipped: list[tuple[str, str]] = []
    for rel in paths:
        p = root / rel
        if not rel.lower().endswith(".pdf") or not present(p):
            continue                                   # not in LFS, or already a pointer
        shown = _git(root, "cat-file", "blob", f":{rel}", check=False)
        oid = _pointer_oid(shown.stdout) if shown.returncode == 0 else None
        if oid is None:
            skipped.append((rel, "not committed as an LFS file"))
            continue
        h = hashlib.sha256()
        with p.open("rb") as fh:
            for block in iter(lambda: fh.read(1 << 20), b""):
                h.update(block)
        if h.hexdigest() != oid:
            skipped.append((rel, "differs from the committed version"))
            continue
        todo.append((rel, oid, shown.stdout))
    if dry_run or not todo:
        return [rel for rel, _, _ in todo], skipped

    store = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
                 .stdout.decode().strip()) / "lfs" / "objects"
    obj = lambda oid: store / oid[:2] / oid[2:4] / oid
    # `git lfs push` uploads from the LFS store. After `git lfs prune` the store
    # may lack an object whose file is still checked out; the file's hash was
    # checked above, so a hard link (no extra disk) puts it back.
    for rel, oid, _ in todo:
        if not obj(oid).is_file():
            obj(oid).parent.mkdir(parents=True, exist_ok=True)
            os.link(root / rel, obj(oid))
    oids = sorted({oid for _, oid, _ in todo})
    for i in range(0, len(oids), 200):                 # keep the command line short
        _git(root, "lfs", "push", "--object-id", remote, *oids[i:i + 200])

    renders = Path(tempfile.gettempdir()) / "sheetpipe_pages"
    for rel, oid, pointer in todo:
        obj(oid).unlink(missing_ok=True)
        (root / rel).unlink()                          # may share an inode with the object
        (root / rel).write_bytes(pointer)
        shutil.rmtree(renders / hashlib.sha1(rel.encode()).hexdigest()[:8], ignore_errors=True)
    # The pointer is the blob already staged, so this changes nothing; it only
    # stops git from reporting the files as modified because their size changed.
    done = [rel for rel, _, _ in todo]
    for i in range(0, len(done), 200):
        _git(root, "add", "--", *done[i:i + 200])
    return done, skipped
