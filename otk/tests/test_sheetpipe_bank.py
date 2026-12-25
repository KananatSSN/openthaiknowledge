"""Tests for the sheet bank index (``sheetpipe bank``).

The property that matters most is :func:`test_rescan_keeps_owned_fields`: the
index is where multi-session digestion progress lives, so a rescan — run on any
machine, with or without the gitignored PDFs — must never erase it.
"""

from __future__ import annotations

import re

import pytest

from otk.tests._bank import needs_bank
from otk.tools.sheetpipe import bank as bk
from otk.tools.sheetpipe.spec import sheet_ids


def fake_probe(path):
    return {"pages": 1, "text_chars": 500, "layout": "numbered", "glyph_damage": 0}


def make_bank(root):
    (root / "rath" / "set").mkdir(parents=True)
    (root / "rath" / "set" / "a.pdf").write_bytes(b"pdf-a")
    (root / "notes.md").write_text("# notes", encoding="utf-8")
    (root / "facts.py").write_text("x = {}", encoding="utf-8")
    (root / "archive.zip").write_bytes(b"zip")
    (root / "HANDOFF.md").write_text("bookkeeping", encoding="utf-8")
    (root / ".hidden").mkdir()
    (root / ".hidden" / "b.pdf").write_bytes(b"pdf-b")
    return root


def test_scan_classifies_and_skips_bookkeeping(tmp_path):
    bank, tally = bk.scan(make_bank(tmp_path), probe=fake_probe)
    assert sorted(bank) == ["archive.zip", "facts.py", "notes.md", "rath/set/a.pdf"]
    assert {k: e.kind for k, e in bank.items()} == {
        "archive.zip": "other", "facts.py": "fact-data",
        "notes.md": "notes", "rath/set/a.pdf": "exam"}
    assert bank["archive.zip"].stage == "ignored"
    assert bank["rath/set/a.pdf"].layout == "numbered"
    assert bank["notes.md"].layout == ""          # only PDFs are probed
    assert tally["added"] == 4


def test_rescan_keeps_owned_fields(tmp_path):
    root = make_bank(tmp_path)
    bank, _ = bk.scan(root, probe=fake_probe)
    bk.set_fields([bank["rath/set/a.pdf"]], sheet_id="rath_set", stage="extracted",
                  note="items 1-12 checked")
    bank["notes.md"].note = "untouched note"

    (root / "rath" / "set" / "a.pdf").write_bytes(b"pdf-a, revised")
    bank, tally = bk.scan(root, bank, probe=fake_probe)

    a = bank["rath/set/a.pdf"]
    assert (a.sheet_id, a.stage, a.note) == ("rath_set", "extracted", "items 1-12 checked")
    assert a.stale, "a file that changed after progressing must be flagged"
    assert not bank["notes.md"].stale
    assert bank["notes.md"].note == "untouched note"
    assert (tally["changed"], tally["unchanged"]) == (1, 3)


def test_compatibility_alias_does_not_create_another_sheet(tmp_path):
    canonical = tmp_path / "math" / "level" / "exam.pdf"
    canonical.parent.mkdir(parents=True)
    canonical.write_bytes(b"pdf-a")
    alias = tmp_path / "old-exam.pdf"
    alias.symlink_to(canonical.relative_to(tmp_path))
    bank, _ = bk.scan(tmp_path, probe=fake_probe)
    assert list(bank) == ["math/level/exam.pdf"]
    assert alias.read_bytes() == canonical.read_bytes()


def test_select_resolves_legacy_file_and_directory_globs(tmp_path, monkeypatch):
    canonical = tmp_path / "mathematics" / "level" / "chapter"
    canonical.mkdir(parents=True)
    (canonical / "exam.pdf").write_bytes(b"pdf-a")
    (tmp_path / "old-chapter").symlink_to(canonical, target_is_directory=True)
    (tmp_path / "old-exam.pdf").symlink_to(canonical / "exam.pdf")
    monkeypatch.setenv("SHEET_BANK", str(tmp_path))
    key = "mathematics/level/chapter/exam.pdf"
    bank = {key: bk.BankEntry(path=key, kind="exam")}
    for pattern in ("old-exam.pdf", "old-chapter/*.pdf", "old-*"):
        assert [e.path for e in bk.select(bank, pattern)] == [key]


def test_fetch_legacy_alias_requests_canonical_lfs_path(tmp_path, monkeypatch):
    from types import SimpleNamespace
    import subprocess

    from otk.tools.sheetpipe.__main__ import cmd_bank_fetch

    (tmp_path / ".git").mkdir()
    canonical = tmp_path / "mathematics" / "exam.pdf"
    canonical.parent.mkdir()
    canonical.write_bytes(b"pdf-a")
    (tmp_path / "old.pdf").symlink_to(canonical)
    key = "mathematics/exam.pdf"
    monkeypatch.setattr(bk, "DEFAULT_ROOT", tmp_path)
    monkeypatch.setenv("SHEET_BANK", str(tmp_path))
    monkeypatch.setenv("SHEET_BANK_DRIVE", "")
    monkeypatch.setattr(bk, "load_bank", lambda: {key: bk.BankEntry(key, "exam")})
    calls = []

    def run(cmd, **kwargs):
        calls.append((cmd, kwargs))
        return SimpleNamespace(returncode=0)

    monkeypatch.setattr(subprocess, "run", run)
    assert cmd_bank_fetch(SimpleNamespace(pattern="old.pdf")) == 0
    assert calls == [(["git", "lfs", "pull", "--include", key, "--exclude", ""],
                      {"cwd": tmp_path})]


@needs_bank
def test_private_bank_uses_canonical_paths_without_legacy_links():
    root = bk.DEFAULT_ROOT
    assert not any(p.is_symlink() for p in root.rglob("*"))
    bank = bk.load_bank()
    for entry in bank.values():
        assert (root / entry.path).is_file(), entry.path
        if entry.kind == "exam" and not entry.path.startswith("outputs/"):
            assert entry.path.split("/")[1] in {"level", "exam-venue"}, entry.path
    assert "roonpii/MANIFEST.json" not in bank
    manifest = bank["_notes/roonpii/MANIFEST.json"]
    assert manifest.stage == "ignored"


def test_reprobe_refreshes_without_staling(tmp_path):
    root = make_bank(tmp_path)
    bank, _ = bk.scan(root, probe=fake_probe)
    bk.set_fields([bank["rath/set/a.pdf"]], stage="extracted", note="kept")
    better = lambda p: {**fake_probe(p), "glyph_damage": 7}
    bank, tally = bk.scan(root, bank, probe=better, reprobe=True)
    a = bank["rath/set/a.pdf"]
    assert (a.glyph_damage, a.stage, a.note, a.stale) == (7, "extracted", "kept", False)
    assert tally["changed"] == 0


def test_lfs_pointer_counts_as_absent(tmp_path):
    # CI checks out without LFS, so a bank PDF is a pointer there. Scanning it
    # must not replace the real record's hash with the pointer's.
    root = make_bank(tmp_path)
    bank, _ = bk.scan(root, probe=fake_probe)
    real = bank["rath/set/a.pdf"].sha256
    (root / "rath" / "set" / "a.pdf").write_bytes(
        b"version https://git-lfs.github.com/spec/v1\noid sha256:abc\nsize 5\n")
    bank, tally = bk.scan(root, bank, probe=fake_probe)
    assert bank["rath/set/a.pdf"].sha256 == real
    assert tally["absent"] == 1 and tally["changed"] == 0
    assert not bk.present(root / "rath" / "set" / "a.pdf")
    assert bk.present(root / "notes.md")


def test_changed_new_file_is_not_stale(tmp_path):
    root = make_bank(tmp_path)
    bank, _ = bk.scan(root, probe=fake_probe)
    (root / "notes.md").write_text("# notes v2", encoding="utf-8")
    bank, _ = bk.scan(root, bank, probe=fake_probe)
    assert not bank["notes.md"].stale


def test_absent_records_survive_a_scan(tmp_path):
    # A worktree has no PDFs (they are gitignored); scanning there must not
    # drop the committed records for them.
    root = make_bank(tmp_path)
    bank, _ = bk.scan(root, probe=fake_probe)
    (root / "rath" / "set" / "a.pdf").unlink()
    bank, tally = bk.scan(root, bank, probe=fake_probe)
    assert "rath/set/a.pdf" in bank
    assert tally["absent"] == 1


def test_duplicates_point_at_first_copy(tmp_path):
    root = make_bank(tmp_path)
    (root / "copy.pdf").write_bytes(b"pdf-a")
    bank, _ = bk.scan(root, probe=fake_probe)
    assert bank["rath/set/a.pdf"].duplicate_of == "copy.pdf"
    assert bank["copy.pdf"].duplicate_of == ""


def test_save_load_roundtrip_omits_defaults(tmp_path):
    bank, _ = bk.scan(make_bank(tmp_path / "bank"), probe=fake_probe)
    bank["notes.md"].note = "เรื่องไฟฟ้า"
    out = tmp_path / "bank.json"
    bk.save_bank(bank, out)
    text = out.read_text("utf-8")
    assert "เรื่องไฟฟ้า" in text                     # Thai stays readable
    assert '"stale"' not in text and '"duplicate_of"' not in text
    assert bk.load_bank(out) == bank


def test_select_and_set(tmp_path):
    bank, _ = bk.scan(make_bank(tmp_path), probe=fake_probe)
    assert [e.path for e in bk.select(bank, "rath/*")] == ["rath/set/a.pdf"]
    assert [e.path for e in bk.select(bank, "notes.md")] == ["notes.md"]
    with pytest.raises(ValueError):
        bk.set_fields(bk.select(bank, "*"), stage="done")


def test_link_digested_covers_identical_copies():
    sid = sheet_ids()[0]
    from otk.tools.sheetpipe.spec import load_sheet
    key = bk._bank_key(load_sheet(sid).source_pdf)
    bank = {key: bk.BankEntry(path=key, kind="exam", sha256="aa"),
            "elsewhere/copy.pdf": bk.BankEntry(path="elsewhere/copy.pdf", kind="exam",
                                               sha256="aa", duplicate_of=key)}
    bk.link_digested(bank, stage_of=lambda s: "green")
    assert {(e.sheet_id, e.stage) for e in bank.values()} == {(sid, "green")}



def test_partial_note_is_read_from_the_note_prefix():
    def entry(note):
        return bk.BankEntry(path="x.pdf", kind="exam", note=note)

    assert entry("PARTIAL 66/75: first six written items reviewed").partial
    assert not entry("PARTIAL 75/75: every item reviewed").partial
    assert entry("PARTIAL PAPER: theory problems 1 and 2 reviewed").partial
    assert not entry("COMPLETE 75/75: all items").partial
    assert not entry("").partial


def test_link_digested_keeps_a_partial_paper_converted():
    sid = sheet_ids()[0]
    from otk.tools.sheetpipe.spec import load_sheet
    key = bk._bank_key(load_sheet(sid).source_pdf)
    bank = {key: bk.BankEntry(path=key, kind="exam", stage="converted",
                              note="PARTIAL 3/9: three items reviewed")}
    bk.link_digested(bank, stage_of=lambda s: "green")
    assert (bank[key].sheet_id, bank[key].stage) == (sid, "converted")


def test_coverage_mark_skips_a_partial_paper(monkeypatch, capsys):
    from argparse import Namespace
    from otk.tools.sheetpipe import __main__ as cli
    from otk.tools.sheetpipe import knowledge as kn

    bank = {
        "done.pdf": bk.BankEntry(path="done.pdf", kind="exam", items=4, stage="converted",
                                 note="COMPLETE 4/4: all items"),
        "half.pdf": bk.BankEntry(path="half.pdf", kind="exam", items=4, stage="converted",
                                 note="PARTIAL 4/9: four items reviewed"),
    }
    monkeypatch.setattr(bk, "load_bank", lambda: bank)
    monkeypatch.setattr(bk, "save_bank", lambda b: None)
    monkeypatch.setattr(kn, "load_all", lambda: [])
    monkeypatch.setattr(kn, "sheet_coverage", lambda path, files: (4, 4, []))
    cli.cmd_knowledge_coverage(Namespace(pattern="*", mark=True))
    assert bank["done.pdf"].stage == "extracted"
    assert bank["half.pdf"].stage == "converted"
    assert "marked 1 fully mapped sheet(s)" in capsys.readouterr().out

# ── Detectors ────────────────────────────────────────────────────────────────

def test_source_tag():
    assert bk.SOURCE_TAG.search("ข้อใดถูก [กสพท คณิต1 (มี.ค. 2567/1)]")
    assert bk.SOURCE_TAG.search("[O-NET 62/14]")
    assert bk.SOURCE_TAG.search("[A-level 2 (มี.ค. 2567/2)]")
    assert not bk.SOURCE_TAG.search("ช่วง [−1, 2] และ [10, 20]")


def test_glyph_damage():
    from otk.tools.sheetpipe.fontfix import raw_damage
    assert raw_damage("ข้อใดต่อไปนี9ถูกต้อง ดังนั9น ถา") >= 3
    assert raw_damage("ทีLรวม ซึMง จ ำนวน") == 3
    assert raw_damage("ชั้น ม.4 ข้อ 5 นี้ถูกต้อง [กสพท คณิต1 (มี.ค. 2567/1)]") == 0


def test_guess_layout():
    q = "ข้อความโจทย์ยาวพอสมควรเพื่อให้ผ่านเกณฑ์ข้อความขั้นต่ำของหน้า " * 3
    numbered = ["\n".join(f"{n}. {q}" for n in range(1, 7))]
    choice = [f"{q} [O-NET 62/{n}]\n1. 2\n2. 3\n3. 4\n4. 5\n5. 6" for n in range(1, 4)]
    assert bk.guess_layout(numbered) == "numbered"
    assert bk.guess_layout(choice) == "choice-block"
    assert bk.guess_layout(["", " "]) == "no-text"


def test_probe_real_pdf(tmp_path):
    fitz = pytest.importorskip("fitz")
    pdf = tmp_path / "sheet.pdf"
    with fitz.open() as doc:
        page = doc.new_page()
        body = "\n".join(f"{n}. Find the value of x in question number {n} here."
                         for n in range(1, 7))
        page.insert_text((50, 72), body, fontsize=9)
        doc.save(pdf)
    got = bk.probe_pdf(pdf)
    assert got["pages"] == 1 and got["layout"] == "numbered"
    assert got["text_chars"] > 100


# ── The committed index ──────────────────────────────────────────────────────

def test_committed_bank_is_consistent():
    bank = bk.load_bank()
    if not bank:
        pytest.skip("no otk/sheets/bank.json yet")
    for e in bank.values():
        assert e.stage in bk.STAGES, e.path
        assert e.kind in {*bk.KIND_BY_SUFFIX.values(), "other"}, e.path
    linked = {e.sheet_id for e in bank.values() if e.sheet_id}
    assert set(sheet_ids()) <= linked, "a digested sheet is missing from bank.json"


@needs_bank
def test_committed_digests_match_the_bank():
    from otk.tools.sheetpipe.convert import digest_paths, load_digest
    converted = [e for e in bk.load_bank().values() if e.items]
    assert all(e.stage not in ("new", "ignored") for e in converted)
    for e in converted:
        js, md = digest_paths(e.path)
        assert js.is_file() and md.is_file(), f"{e.path}: digest missing"
        d = load_digest(e.path)
        assert d["sha256"] == e.sha256, f"{e.path}: digest is of another version"
        partial = re.match(r"PARTIAL (\d+)/(\d+):", e.note)
        if partial:
            reviewed, total = map(int, partial.groups())
            assert e.stage == "converted", e.path
            assert 0 < reviewed < total == e.items, e.path
            assert len(d["items"]) == reviewed, e.path
            assert d["note"].startswith(f"PARTIAL {reviewed}/{total}:"), e.path
        else:
            assert len(d["items"]) == e.items > 0, e.path
        assert all(it["stem"].strip() for it in d["items"]), e.path


def test_only_a_clone_of_the_private_bank_counts_as_the_bank(tmp_path):
    own = tmp_path / "own"
    (own / "contrib" / "me").mkdir(parents=True)
    assert not bk.has_private_bank(own)
    clone = tmp_path / "clone"
    (clone / ".git").mkdir(parents=True)
    (clone / ".git" / "config").write_text(
        '[remote "origin"]\n\turl = https://github.com/KananatSSN/openthaiknowledge-bank.git\n', "utf-8")
    assert bk.has_private_bank(clone)


def test_prune_refuses_without_the_private_bank(tmp_path, monkeypatch):
    from otk.tools.sheetpipe.__main__ import main
    saved = []
    monkeypatch.setattr(bk, "save_bank", lambda bank, path=bk.BANK_FILE: saved.append(bank))
    assert main(["bank", "prune", "--root", str(tmp_path)]) == 1
    assert not saved


@pytest.mark.skipif(__import__("shutil").which("git-lfs") is None, reason="needs git-lfs")
def test_evict_returns_digested_pdfs_to_pointers(tmp_path, monkeypatch):
    import subprocess

    def git(cwd, *args):
        return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True)

    remote, root = tmp_path / "remote.git", tmp_path / "bank"
    git(tmp_path, "init", "-q", "--bare", str(remote))
    git(tmp_path, "init", "-q", str(root))
    for k, v in [("user.email", "t@t"), ("user.name", "t"), ("commit.gpgsign", "false")]:
        git(root, "config", k, v)
    git(root, "lfs", "install", "--local")
    (root / ".gitattributes").write_text("*.pdf filter=lfs diff=lfs merge=lfs -text\n")
    (root / "a.pdf").write_bytes(b"%PDF-a" * 100)
    (root / "edited.pdf").write_bytes(b"%PDF-e" * 100)
    git(root, "add", ".")
    git(root, "commit", "-q", "-m", "sheets")
    git(root, "remote", "add", "origin", remote.as_uri())
    (root / "edited.pdf").write_bytes(b"%PDF-changed")
    (root / "new.pdf").write_bytes(b"%PDF-new")

    done, skipped = bk.evict(root, ["a.pdf", "edited.pdf", "new.pdf"], dry_run=True)
    assert done == ["a.pdf"] and bk.present(root / "a.pdf")
    assert dict(skipped) == {"edited.pdf": "differs from the committed version",
                             "new.pdf": "not committed as an LFS file"}

    # As after `git lfs prune`: the file is checked out but not in the LFS store.
    for p in (root / ".git" / "lfs" / "objects").rglob("*"):
        if p.is_file():
            p.unlink()
    done, _ = bk.evict(root, ["a.pdf", "edited.pdf", "new.pdf"])
    assert done == ["a.pdf"]
    assert bk.is_lfs_pointer(root / "a.pdf")
    assert bk.present(root / "edited.pdf") and bk.present(root / "new.pdf")
    assert not list((root / ".git" / "lfs" / "objects").rglob(
        bk._pointer_oid((root / "a.pdf").read_bytes())))
    assert git(root, "status", "--porcelain", "a.pdf").stdout == b""
    # The object went to the remote, so a fetch brings the file back.
    git(root, "lfs", "pull", "--include", "a.pdf", "--exclude", "")
    assert (root / "a.pdf").read_bytes() == b"%PDF-a" * 100


@pytest.mark.skipif(__import__("shutil").which("git-lfs") is None, reason="needs git-lfs")
def test_drive_copy_serves_fetch_and_evict_without_lfs(tmp_path, monkeypatch, capsys):
    """The whole round trip works while GitHub LFS refuses everything."""
    import subprocess
    from types import SimpleNamespace

    from otk.tools.sheetpipe.__main__ import cmd_bank_evict, cmd_bank_fetch

    def git(*args):
        return subprocess.run(["git", *args], cwd=root, check=True, capture_output=True)

    root, drive = tmp_path / "bank", tmp_path / "drive"
    root.mkdir()
    drive.mkdir()
    git("init", "-q")
    for k, v in [("user.email", "t@t"), ("user.name", "t"), ("commit.gpgsign", "false")]:
        git("config", k, v)
    git("lfs", "install", "--local")
    git("remote", "add", "origin", (tmp_path / "no-such-remote.git").as_uri())
    (root / ".gitattributes").write_text("*.pdf filter=lfs diff=lfs merge=lfs -text\n")
    good, other, absent = "ข้อสอบ, 1 [a].pdf", "other.pdf", "absent.pdf"
    for name in (good, other, absent):
        (root / name).write_bytes(b"%PDF-" + name.encode() * 50)
    git("add", ".")
    git("commit", "-q", "-m", "sheets")
    (drive / good).write_bytes((root / good).read_bytes())
    (drive / other).write_bytes(b"%PDF-not the same")
    monkeypatch.setattr(bk, "DEFAULT_ROOT", root)
    monkeypatch.setenv("SHEET_BANK", str(root))
    monkeypatch.setenv("SHEET_BANK_DRIVE", str(drive))
    monkeypatch.setattr(bk, "load_bank", lambda: {n: bk.BankEntry(n, "exam") for n in (good, other, absent)})

    # Only the file with the same content in Drive is given up; the others are kept.
    done, skipped = bk.evict(root, [good, other, absent], drive=drive)
    assert done == [good] and {rel for rel, _ in skipped} == {other, absent}
    assert bk.is_lfs_pointer(root / good)
    assert bk.present(root / other) and bk.present(root / absent)
    assert git("status", "--porcelain").stdout == b""
    assert cmd_bank_evict(SimpleNamespace(pattern=other, dry_run=False)) == 1

    assert cmd_bank_fetch(SimpleNamespace(pattern=good)) == 0
    assert (root / good).read_bytes() == (drive / good).read_bytes()
    assert git("status", "--porcelain").stdout == b""
    assert "1 file(s) from Google Drive" in capsys.readouterr().out

    # A Drive copy that differs is never put into the bank.
    pointer = git("cat-file", "blob", f":{other}").stdout
    (root / other).write_bytes(pointer)
    fetched, failed = bk.fetch_from_drive(root, [other], drive)
    assert fetched == [] and [rel for rel, _ in failed] == [other]
    assert (root / other).read_bytes() == pointer
    assert not list(root.glob("*.part"))


def test_drive_root_can_be_named_or_turned_off(tmp_path, monkeypatch):
    monkeypatch.setenv("SHEET_BANK_DRIVE", str(tmp_path))
    assert bk.drive_root() == tmp_path
    monkeypatch.setenv("SHEET_BANK_DRIVE", str(tmp_path / "gone"))
    assert bk.drive_root() is None
    monkeypatch.setenv("SHEET_BANK_DRIVE", "")
    assert bk.drive_root() is None
