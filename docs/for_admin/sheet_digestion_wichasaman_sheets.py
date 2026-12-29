"""Write ``sheet.json`` for the วิชาสามัญ คณิตศาสตร์ sheets (re-runnable).

Each paper's solvers live in ``otk/sheets/wichasaman<bank number>_math/qNN.py``.
This builds the sheet record around them from these places:

* the bank digest (``openthaiknowledge-bank/_digest/…json``): the source text,
  page and printed answer of every item;
* for the OneClickMath papers, which print no key, the option numbers keyed in the
  Rathcenter chapter worksheets that hold the same questions (``กสพท คณิต… (…/n)``);
  the build stops if one disagrees;
* each solver's docstring: its first line, after ``ข้อ n — ``, is the title;
* the knowledge units that claim the item's exam tag: the topic is the
  topic of the first claiming unit's file.

Usage: ``python docs/for_admin/sheet_digestion_wichasaman_sheets.py 19995 19980 …``
"""
import ast
import importlib
import json
import re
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


def worksheet_keys(paper_tag: str) -> dict[int, tuple[str, str]]:
    """``{item number: (keyed answer, worksheet)}`` for one paper, from the chapter worksheets."""
    twin = paper_tag.replace('วิชาสามัญ คณิตศาสตร์ ', 'กสพท คณิต')   # '<paper> (<sitting>'
    out = {}
    for p in sorted((BANK / '_digest' / 'mathematics').rglob('*.json')):
        text = p.read_text()
        if twin not in text:
            continue
        for it in json.loads(text)['items']:
            m = re.fullmatch(re.escape(twin) + r'/(\d+)\)', it.get('tag') or '')
            key = re.match(r'\(?(\d+(?:\.\d+)?)\b', it.get('answer') or '')   # '4', '(5) −4', '0.45'
            if m and key:
                n = int(m[1])
                assert out.setdefault(n, (key[1], p.stem))[0] == key[1], (twin, n, p.stem)
    return out


def worksheet_note(it: dict, keys: dict) -> str:
    n = it['number']
    if n not in keys:
        return 'เอกสารไม่มีเฉลย และไม่พบเฉลยในใบงานอื่น; คำตอบได้จากตัวแก้และการตรวจแยกอิสระ'
    key, sheet = keys[n]
    keyed = it['choices'][key] if it.get('choices') else key
    ours = it['answer'] if it.get('choices') else it['answer'].split()[0]    # drop a fill-in's unit
    assert ours == keyed, (it['tag'], it['answer'], keyed)
    shown = f'ตัวเลือก ({key}) {keyed}' if it.get('choices') else key
    return f'เอกสารไม่มีเฉลย; ใบงาน Rathcenter "{sheet}" เฉลยข้อเดียวกันว่า {shown}; ตัวแก้ให้คำตอบเดียวกัน'


def build(pdf_glob: str, sheet_id: str, folder: str = UPPER, edition: str = 'Rathcenter'):
    pdf = next((BANK / folder).glob(pdf_glob))
    rel = pdf.relative_to(BANK).as_posix()
    digest = json.loads((BANK / '_digest' / rel).with_suffix('.json').read_text())
    pkg = ROOT / 'otk' / 'sheets' / sheet_id
    topics = topics_by_tag()
    first_tag = digest['items'][0]['tag']                 # '<paper> (<sitting>/1)'
    paper = first_tag.rsplit('/', 1)[0] + ')'
    printed_key = edition == 'Rathcenter'
    keys = {} if printed_key else worksheet_keys(first_tag.rsplit('/', 1)[0])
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
            'note': (f"เฉลยที่พิมพ์ในเอกสาร: {it.get('answer', '')}; ตัวแก้ให้คำตอบเดียวกัน"
                     if printed_key else worksheet_note(it, keys)),
        })
    sheet = {
        'sheet_id': sheet_id,
        'title': f'{paper} ฉบับเรียบเรียงใหม่โดย {edition}',
        'source_pdf': f'openthaiknowledge-bank/{rel}',
        'subject': 'คณิตศาสตร์',
        'level': 'ม.6',
        'note': NOTE if all(it.get('choices') for it in digest['items']) else NOTE_FILL_IN,
        'items': items,
    }
    (pkg / 'sheet.json').write_text(json.dumps(sheet, ensure_ascii=False, indent=2) + '\n')
    print(f'{sheet_id}: {len(items)} items' + ('' if printed_key else f', {len(keys)} keyed in worksheets'))


if __name__ == '__main__':
    for arg in sys.argv[1:]:
        if list((BANK / UPPER).glob(f'{arg}-*-Rathcenter.pdf')):
            build(f'{arg}-*-Rathcenter.pdf', f'wichasaman{arg}_math')
        else:
            build(f'{arg}-*-PDF-30.pdf', f'wichasaman{arg}_math', edition='OneClickMath')
