"""Write ``sheet.json`` for the TEDET mathematics papers of ม.2 (re-runnable).

The rest of each record comes from the bank digest, the solver's docstring (title) and the unit that claims the item's
tag (topic).

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_tedet_m2_sheets.py``
"""
import importlib
import json

import sheet_digestion_wichasaman_sheets as base

FOLDER = 'mathematics/level'
# bank number -> year of the test
PAPERS = {2579: '2557', 2577: '2558', 2575: '2559', 11009: '2560', 9445: '2561', 2571: '2562 รอบ All Star',
          10824: '2562', 11098: '2563', 10639: '2564', 9948: '2565', 10385: '2566', 9756: '2567',
          2557: '2568', 2555: '2569'}
# papers with a printed answer key
KEYED = set()
# (bank number, item) -> how the item is read
NOTES = {
    (10385, 20): 'นับรูปสี่เหลี่ยมคางหมูที่มีด้านหนึ่งอยู่บนเส้นทแยงมุมด้วย',
    (9756, 3): 'เทียบร้อยละของสองปีโดยตรง (18% เหลือ 6%)',
    (9756, 25): 'นับเส้นตรงที่ผ่านจุดยอดของรูปสามเหลี่ยมเพียงจุดเดียวด้วย',
    (2557, 12): 'นับเฉพาะรูปที่ได้จากการสะท้อนครั้งเดียว (รูปที่ 1 และ 5)',
    (2571, 10): 'ถือว่าพื้นที่ฝนตกของสองวันเป็นอิสระต่อกัน',
    (2571, 19): 'ร้อยละในตารางของต้นฉบับรวมกันเกิน 100 แต่ค่าของเลขโดด 4 ที่ใช้คือ 9.7%',
    (2571, 29): 'ถือว่ามีแก้วให้ทดลองได้มากกว่าหนึ่งใบ',
    (11098, 4): 'ใช้ค่าจากตาราง: 3 × 1.792 = 5.376 (ค่าจริงปัดได้ 5.375)',
    (11098, 24): 'a ในเศษส่วนอย่างต่ำ a/b ไม่ใช่ a ในความยาวด้าน',
    (9948, 12): 'ลูกบาศก์ลูกบนวางเสมอหน้าและหลังของสองลูกล่างตามรูป',
    (2575, 21): 'กำลังสองของจำนวนเต็มที่เป็นเลขโดดคือ 0, 1, 4 และ 9',
    (11009, 9): 'ล้อทั้งสองเคลื่อนที่ไปทางซ้ายตามลูกศร ล้อ B จึงไล่ตามล้อ A',
    (11009, 23): 'ความยาวแท่งไม้ A และ B ในรูปตัวอย่างสลับกับในโจทย์ แต่ผลบวกเท่ากัน',
}


def build(number):
    sheet_id = f'tedet{number}_math'
    pdf, = (base.BANK / FOLDER).glob(f'secondary-*/{number}-*.pdf')
    rel = pdf.relative_to(base.BANK).as_posix()
    digest = json.loads((base.BANK / '_digest' / rel).with_suffix('.json').read_text())
    pkg = base.ROOT / 'otk' / 'sheets' / sheet_id
    topics, items = base.topics_by_tag(), []
    for it in digest['items']:
        n = it['number']
        choices = '  '.join(f'({k}) {v}' for k, v in it.get('choices', {}).items())
        source = 'ต้นฉบับไม่มีเฉลย คำตอบได้จากตัวแก้และการตรวจอิสระ'
        if number in KEYED:
            source = 'คำตอบได้จากตัวแก้และการตรวจอิสระ' if (number, n) in NOTES else 'เฉลยท้ายเอกสารตรงกับตัวแก้'
        if (number, n) in NOTES:
            source += '; ' + NOTES[number, n]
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
            'note': source,
        })
    sheet = {
        'sheet_id': sheet_id,
        'title': f'TEDET คณิตศาสตร์ ม.2 ปี {PAPERS[number]}',
        'source_pdf': f'openthaiknowledge-bank/{rel}',
        'subject': 'คณิตศาสตร์',
        'level': 'ม.2',
        'note': base.NOTE_FILL_IN,
        'items': items,
    }
    (pkg / 'sheet.json').write_text(json.dumps(sheet, ensure_ascii=False, indent=2) + '\n')
    print(f'{sheet_id}: {len(items)} items')


if __name__ == '__main__':
    for number in PAPERS:
        build(number)
