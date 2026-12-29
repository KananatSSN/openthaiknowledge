"""Write ``sheet.json`` for the ม.6 O-NET mathematics sheets (re-runnable).

Solvers: ``otk/sheets/onet<bank number>_math/qNN.py``. The rest of each record comes from the bank
digest, the solver's docstring (title) and the unit that claims the item's tag (topic), as in
``sheet_digestion_wichasaman_sheets.py``.

``PAPERS`` holds the filled-in answer sheets, read from their pages: at the end of the file itself, or for
``20012`` (a retyped copy without a key) at the end of the scan of the same paper, ``27098-O-NET-.6-2563-04-64.pdf``.
The three oldest papers and that of ก.พ. 2559 have no key (``None``).
The build stops if one of the answer sheets, or one of the Rathcenter worksheets, disagrees with a solver.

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
    # no key in the bank: every answer rests on the solver and its separate check
    103154: ('ก.พ. 2552', 2551, None, '', []),
    103143: ('ก.พ. 2553', 2552, None, '', []),
    103128: ('ก.พ. 2554', 2553, None, '', []),
    939934: ('ก.พ. 2559', 2558, None, '', []),
    2944650: ('มี.ค. 2562', 2561, 'ท้ายเอกสาร (PDF หน้า 33–34)', '12511543151543343212424324524523',
              ['14', '36', '3.75', '35', '45', '32', '18', '6']),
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
    (103154, 6): 'โจทย์ถามข้อที่เป็นเท็จ คำตอบบันทึกเป็นหมายเลขตัวเลือก',
    (103154, 22): 'ตัวเลือกเป็นรูปกราฟ คำตอบบันทึกเป็นหมายเลขตัวเลือก',
    (103154, 31): 'ใช้ตำแหน่งเปอร์เซ็นไทล์ k(n + 1)/100 ได้ 15.6 ซึ่งใกล้ 15.7 ที่สุด',
    (103154, 32): 'คำตอบมาจากการเทียบว่ารูปแบบใดจัดกลุ่มข้อมูลให้เห็นการกระจาย',
    (103154, 34): 'คำตอบมาจากนิยาม: ความเชื่อไม่ใช่ข้อมูลที่ตรวจสอบได้',
    (103143, 25): 'ขึ้นกับนิยาม: ตัวแก้ใช้ปริภูมิตัวอย่าง = เซตของผลลัพธ์ที่เป็นไปได้พอดี จึงได้ S เท่านั้น (ตัวเลือก 2) '
                  'ถ้ายอมให้เซตที่มีผลลัพธ์ครบแต่มีตัวเกินเป็นปริภูมิตัวอย่างด้วย จะได้ S และ T (ตัวเลือก 1); ควรเทียบกับเฉลยของ สทศ. ถ้าพบ',
    (103143, 36): 'คำตอบมาจากลำดับขั้นตอนของการใช้สถิติเพื่อตัดสินใจ',
    (103128, 2): 'ตัวเลือกเป็นแผนภาพเวนน์ คำตอบบันทึกเป็นหมายเลขตัวเลือก',
    (103128, 22): 'ตีความว่านักเรียนทั้ง 200 คนชอบอย่างน้อยหนึ่งอย่าง โจทย์ไม่ได้บอกไว้ และถ้าไม่ตีความเช่นนี้จะหาคำตอบไม่ได้',
    (103128, 37): 'ส่วนเบี่ยงเบนมาตรฐานหารด้วย n (ถ้าหารด้วย n − 1 จะไม่มี x และ y ที่เป็นไปได้)',
    (103128, 40): 'ใช้ตำแหน่งเปอร์เซ็นไทล์ k(n + 1)/100',
    (939934, 6): 'ใบงานที่ติดป้าย O-NET 59/6 เฉลยตัวเลือก 5 ตรงกัน',
    (939934, 19): 'เมื่อ x, y ≥ 0 ตัวเลือก 2 และ 5 ให้บริเวณเดียวกัน; ตัวเลือก 2 คืออสมการตามที่โจทย์กำหนด',
    (939934, 28): 'ใช้ตำแหน่งเปอร์เซ็นไทล์ k(n + 1)/100',
    (939934, 29): 'ใบงานที่ติดป้าย O-NET 59/29 เฉลยตัวเลือก 5 ตรงกัน',
    (939934, 39): 'ส่วนเบี่ยงเบนมาตรฐานของกลุ่มตัวอย่าง (หารด้วย n − 1); ถ้าหารด้วย n จะได้ 60',
    (2944650, 10): 'ตัวเลือกเป็นแผนภาพ คำตอบบันทึกเป็นหมายเลขตัวเลือก',
    (2944650, 12): 'ตัวเลือกเป็นแผนภาพ คำตอบบันทึกเป็นหมายเลขตัวเลือก',
    (2944650, 39): 'ใช้ตำแหน่งเปอร์เซ็นไทล์ k(n + 1)/100',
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
    extra = f'; {EXTRA[number, n]}' if (number, n) in EXTRA else ''
    if pages is None:
        assert n not in keys, (it['tag'], keys[n])
        return 'ไม่มีเฉลยพิมพ์ในคลัง คำตอบมาจากตัวแก้และการตรวจแยก' + extra
    key = options[n - 1] if n <= len(options) else fill_in[n - len(options) - 1]
    if key == '-':                      # 2568/1 is three yes/no statements
        key = 'ไม่ใช่, ใช่, ใช่'
    parts = [f'กระดาษคำตอบที่ระบายไว้{pages} ตอบ {same(key)}']
    if n in keys:
        parts.append(f'ใบงาน Rathcenter "{keys[n][1]}" เฉลยว่า {same(keys[n][0])}')
    out = '; '.join([*parts, 'ตัวแก้ให้คำตอบเดียวกัน'])
    return out + extra


def build(number):
    sitting, year, pages, options, fill_in = PAPERS[number]
    sheet_id = f'onet{number}_math'
    pdf, = (base.BANK / FOLDER).glob(f'{number}-*.pdf')
    rel = pdf.relative_to(base.BANK).as_posix()
    digest = json.loads((base.BANK / '_digest' / rel).with_suffix('.json').read_text())
    pkg = base.ROOT / 'otk' / 'sheets' / sheet_id
    topics, keys = base.topics_by_tag(), worksheet_keys(sitting)
    assert pages is None or len(options) + len(fill_in) == len(digest['items'])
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
        'note': base.NOTE if all(it.get('choices') for it in digest['items']) else base.NOTE_FILL_IN,
        'items': items,
    }
    (pkg / 'sheet.json').write_text(json.dumps(sheet, ensure_ascii=False, indent=2) + '\n')
    print(f'{sheet_id}: {len(items)} items, {len(keys)} keyed in worksheets')


if __name__ == '__main__':
    for number in PAPERS:
        build(number)
