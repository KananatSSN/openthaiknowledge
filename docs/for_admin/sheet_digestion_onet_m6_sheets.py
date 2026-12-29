"""Write ``sheet.json`` for the ม.6 O-NET mathematics sheets (re-runnable).

Solvers: ``otk/sheets/onet<bank number>_math/qNN.py``. The rest of each record comes from the bank
digest, the solver's docstring (title) and the unit that claims the item's tag (topic), as in
``sheet_digestion_wichasaman_sheets.py``.

``PAPERS`` holds the filled-in answer sheets, read from their pages: at the end of the file itself, or for
``20012`` (a retyped copy without a key) at the end of the scan of the same paper, ``27098-O-NET-.6-2563-04-64.pdf``.
The build stops if one of them, or one of the Rathcenter worksheets, disagrees with a solver.

Usage: ``python docs/for_admin/sheet_digestion_onet_m6_sheets.py``
"""
import importlib
import json
import re

import sheet_digestion_wichasaman_sheets as base

FOLDER = 'mathematics/level/secondary-6'
# bank number -> (sitting, school year, where the answer sheet is, option numbers, fill-in answers)
PAPERS = {
    103114: ('ก.พ. 2560', 2559, 'ท้ายเอกสาร (PDF หน้า 32–33)', '32132435543324245513541243125151',
             ['60', '4089', '275', '15', '11', '140', '19', '0.6']),
    103096: ('มี.ค. 2561', 2560, 'ท้ายเอกสาร (PDF หน้า 33–34)', '1514245252544515321324313143',
             ['2', '15', '4', '9900', '27', '3', '9', '42', '8', '7', '84', '0.9']),
    20012: ('มี.ค. 2564', 2563, 'ท้ายฉบับสแกนของข้อสอบเดียวกัน 27098-O-NET-.6-2563-04-64.pdf (หน้า 32–33)',
            '452425423433214345351115', ['30', '14', '603', '35', '34', '6', '12', '300']),
    103073: ('ก.พ. 2563', 2562, 'ท้ายเอกสาร (PDF หน้า 33–34)', '42155134143323325515234424121325',
             ['0.75', '7.5', '80', '2', '630', '26', '10', '20']),
    27103: ('ก.พ. 2565', 2564, 'ท้ายเอกสาร (PDF หน้า 23–24)', '21543421414352332551', ['6', '16', '12', '0.1', '0.3']),
    7783: ('ปีการศึกษา 2568', 2568, 'ท้ายเอกสาร (PDF หน้า 21)', '-5153155515442544325',
           ['45', '3.5', '816', '100', '75']),
}
EXTRA = {
    (103114, 12): 'ตัวเลือกเป็นรูป จึงบันทึกเป็นคำบรรยาย',
    (103114, 25): 'ตัวแก้คิดค่าที่ e⁻ᵏ = 1/2',
    (103114, 39): 'ใช้ตำแหน่งเปอร์เซ็นไทล์ k(n + 1)/100',
    (103096, 39): 'ใช้ตำแหน่งเปอร์เซ็นไทล์ k(n + 1)/100',
    (20012, 21): 'ตัวเลือกเป็นแผนภาพกล่อง คำตอบบันทึกเป็นหมายเลขตัวเลือก; ใช้ตำแหน่งควอร์ไทล์ r(n + 1)/4',
    (20012, 22): 'ตัวเลือกเป็นแผนภาพจุด คำตอบบันทึกเป็นหมายเลขตัวเลือก; ใช้ตำแหน่งควอร์ไทล์ r(n + 1)/4',
    (20012, 23): 'เทียบการกระจายด้วยสัมประสิทธิ์การแปรผัน เพราะโจทย์ให้ค่าเฉลี่ยมา ถ้าเทียบด้วย s จะได้ลำดับกลับกัน; '
                 'ข้อมูลชุดที่ 1 พิมพ์ x₅ แทน x₈',
    (20012, 32): 'ใช้ตำแหน่งควอร์ไทล์ r(n + 1)/4',
    (103073, 11): 'ตัวเลือกเป็นแผนภาพ คำตอบบันทึกเป็นหมายเลขตัวเลือก',
    (103073, 24): 'ใช้ตำแหน่งเปอร์เซ็นไทล์ k(n + 1)/100',
    (103073, 28): 'ส่วนเบี่ยงเบนมาตรฐานของกลุ่มตัวอย่าง (หารด้วย n − 1)',
    (27103, 15): 'ข้อความ (ข) เป็นจริงเมื่อใช้ส่วนเบี่ยงเบนมาตรฐานของประชากร (หารด้วย n); ใช้ตำแหน่งควอร์ไทล์ r(n + 1)/4',
    (27103, 25): 'ความสูงของแท่งอ่านจากสเกลของแผนภูมิ',
    (7783, 1): 'ข้อเลือกตอบเชิงซ้อน บันทึกคำตอบของข้อ 1.1, 1.2, 1.3 ตามลำดับ; อ่าน A ⊂ B ว่า A เท่ากับ B ได้',
    (7783, 12): 'ใช้ตำแหน่ง k(n + 1)/100',
    (7783, 14): 'ใช้ตำแหน่งควอร์ไทล์ r(n + 1)/4',
    (7783, 17): 'ใช้ตำแหน่งควอร์ไทล์ r(n + 1)/4',
}


def worksheet_keys(sitting):
    """``{item: (keyed answer, worksheet)}``; an answer the text layer lost is skipped."""
    out = {}
    for p in sorted((base.BANK / '_digest' / 'mathematics').rglob('*.json')):
        text = p.read_text()
        if f'O-NET ({sitting}/' not in text:
            continue
        for it in json.loads(text)['items']:
            m = re.fullmatch(rf'O-NET \({re.escape(sitting)}/(\d+)\)', it.get('tag') or '')
            key = re.fullmatch(r'\(?(\d+(?:\.\d+)?)\)?', it.get('answer') or '')
            if m and key:
                assert out.setdefault(int(m[1]), (key[1], p.stem))[0] == key[1], (sitting, m[1], p.stem)
    return out


def note(number, it, keys):
    _, _, pages, options, fill_in = PAPERS[number]
    n, choices = it['number'], it.get('choices')

    def same(key):
        good = it['answer'] == choices[key] if choices else (it['answer'] == key or float(it['answer']) == float(key))
        assert good, (it['tag'], it['answer'], key)
        return f'ตัวเลือก ({key}) {choices[key]}' if choices else key
    key = options[n - 1] if n <= len(options) else fill_in[n - len(options) - 1]
    if key == '-':                      # 2568/1 is three yes/no statements
        key = 'ไม่ใช่, ใช่, ใช่'
    parts = [f'กระดาษคำตอบที่ระบายไว้{pages} ตอบ {same(key)}']
    if n in keys:
        parts.append(f'ใบงาน Rathcenter "{keys[n][1]}" เฉลยว่า {same(keys[n][0])}')
    out = '; '.join([*parts, 'ตัวแก้ให้คำตอบเดียวกัน'])
    return out + (f'; {EXTRA[number, n]}' if (number, n) in EXTRA else '')


def build(number):
    sitting, year, _, options, fill_in = PAPERS[number]
    sheet_id = f'onet{number}_math'
    pdf, = (base.BANK / FOLDER).glob(f'{number}-*.pdf')
    rel = pdf.relative_to(base.BANK).as_posix()
    digest = json.loads((base.BANK / '_digest' / rel).with_suffix('.json').read_text())
    pkg = base.ROOT / 'otk' / 'sheets' / sheet_id
    topics, keys = base.topics_by_tag(), worksheet_keys(sitting)
    assert len(options) + len(fill_in) == len(digest['items'])
    items = []
    for it in digest['items']:
        n = it['number']
        choices = '  '.join(f'({k}) {v}' for k, v in it.get('choices', {}).items())
        items.append({
            'number': n,
            'solver': f'q{n:02d}',
            'title': base.title_of(pkg / f'q{n:02d}.py', n),
            'source': it['stem'] + ('\n' + choices if choices else ''),
            'page': it['pages'][0] if it.get('pages') else 0,
            'figure': 'อ่านค่าจากรูปหรือตาราง; ดู docstring ของตัวแก้' if it.get('figure') else '',
            'figure_asset': '',
            'topic': topics[it['tag']],
            'answer': str(importlib.import_module(f'otk.sheets.{sheet_id}.q{n:02d}').ANSWER),
            'generator': '',
            'note': note(number, it, keys),
        })
    sheet = {
        'sheet_id': sheet_id,
        'title': f'O-NET คณิตศาสตร์ ม.6 ปีการศึกษา {year}' + ('' if 'ปี' in sitting else f' (สอบ {sitting})'),
        'source_pdf': f'openthaiknowledge-bank/{rel}',
        'subject': 'คณิตศาสตร์',
        'level': 'ม.6',
        'note': base.NOTE_FILL_IN,
        'items': items,
    }
    (pkg / 'sheet.json').write_text(json.dumps(sheet, ensure_ascii=False, indent=2) + '\n')
    print(f'{sheet_id}: {len(items)} items, {len(keys)} keyed in worksheets')


if __name__ == '__main__':
    for number in PAPERS:
        build(number)
