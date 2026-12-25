"""Write ``sheet.json`` for the วิชาสามัญ คณิตศาสตร์ sheets (re-runnable).

Each paper's solvers live in ``otk/sheets/wichasaman<bank number>_math/qNN.py``.
This builds the sheet record around them from three places:

* the bank digest (``openthaiknowledge-bank/_digest/…json``): the source text,
  page and printed answer of every item;
* each solver's docstring: its first line, after ``ข้อ n — ``, is the title;
* the knowledge units that claim the item's exam tag: the topic is the
  topic of the first claiming unit's file.

Usage: ``python docs/for_admin/sheet_digestion_wichasaman_sheets.py 19995 19996 …``
"""
import ast
import importlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BANK = ROOT / 'openthaiknowledge-bank'
UPPER = 'mathematics/level/upper-secondary'

NOTE = ('ทุกข้อมีตัวแก้ (solve) และการตรวจแยกอิสระ (check) ที่ตรงกันทั้งที่ค่าคงที่เดิมและที่ VARIANTS; '
        'ข้อสอบเป็นแบบเลือกตอบ คำตอบบันทึกเป็นค่าของตัวเลือกที่ถูก ในรูปที่ docstring ของตัวแก้ระบุ; '
        'ยังไม่มีชุดโจทย์ที่สร้างจากข้อสอบนี้ (generator ว่าง)')
NOTE_FILL_IN = NOTE.replace(
    'ข้อสอบเป็นแบบเลือกตอบ คำตอบบันทึกเป็นค่าของตัวเลือกที่ถูก',
    'ข้อที่ไม่มีตัวเลือกเป็นแบบระบายตัวเลข คำตอบบันทึกเป็นจำนวนนั้น; ข้อแบบเลือกตอบบันทึกเป็นค่าของตัวเลือกที่ถูก')


def topics_by_tag():
    out = {}
    for p in sorted((ROOT / 'otk' / 'knowledge' / 'math').glob('*.json')):
        data = json.loads(p.read_text())
        for u in data['units']:
            for s in u.get('sources', []):
                if 'tag' in s:
                    out.setdefault(s['tag'], data['topic'])
    return out


def title_of(path: Path, number: int) -> str:
    doc = ast.get_docstring(ast.parse(path.read_text())) or ''
    first = doc.split('\n\n')[0].replace('\n', ' ')
    prefix = f'ข้อ {number} — '
    assert first.startswith(prefix), (path, first[:40])
    first = first[len(prefix):]
    return first if len(first) <= 72 else first[:71] + '…'


def build(pdf_glob: str, sheet_id: str, folder: str = UPPER):
    pdf = next((BANK / folder).glob(pdf_glob))
    rel = pdf.relative_to(BANK).as_posix()
    digest = json.loads((BANK / '_digest' / rel).with_suffix('.json').read_text())
    pkg = ROOT / 'otk' / 'sheets' / sheet_id
    topics = topics_by_tag()
    first_tag = digest['items'][0]['tag']                 # '<paper> (<sitting>/1)'
    paper = first_tag.rsplit('/', 1)[0] + ')'
    items = []
    for it in digest['items']:
        n = it['number']
        solver = pkg / f'q{n:02d}.py'
        if not solver.exists():
            continue
        choices = '  '.join(f'({k}) {v}' for k, v in it.get('choices', {}).items())
        items.append({
            'number': n,
            'solver': solver.stem,
            'title': title_of(solver, n),
            'source': it['stem'] + ('\n' + choices if choices else ''),
            'page': it['pages'][0] if it.get('pages') else 0,
            'figure': 'อ่านค่าจากรูปหรือตาราง; ดู docstring ของตัวแก้' if it.get('figure') else '',
            'figure_asset': '',
            'topic': topics.get(it['tag'], ''),
            'answer': str(importlib.import_module(f'otk.sheets.{sheet_id}.{solver.stem}').ANSWER),
            'generator': '',
            'note': f"เฉลยที่พิมพ์ในเอกสาร: {it.get('answer', '')}; ตัวแก้ให้คำตอบเดียวกัน",
        })
    sheet = {
        'sheet_id': sheet_id,
        'title': f'{paper} ฉบับเรียบเรียงใหม่โดย Rathcenter',
        'source_pdf': f'openthaiknowledge-bank/{rel}',
        'subject': 'คณิตศาสตร์',
        'level': 'ม.6',
        'note': NOTE if all(it.get('choices') for it in digest['items']) else NOTE_FILL_IN,
        'items': items,
    }
    (pkg / 'sheet.json').write_text(json.dumps(sheet, ensure_ascii=False, indent=2) + '\n')
    print(f'{sheet_id}: {len(items)} items')


if __name__ == '__main__':
    for arg in sys.argv[1:]:
        build(f'{arg}-*-Rathcenter.pdf', f'wichasaman{arg}_math')
