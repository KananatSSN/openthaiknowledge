"""Idempotently claim the reviewed TPhO 2566 Faraday-effect wave."""

from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
SOURCE = "physics/level/upper-secondary/posn-physics/tpho-66-physics/TPhO2023_Theory_Question.pdf"

UNITS = [
    (
        "left-field",
        (10,),
        "สนามของโหมดวงกลมซ้าย",
        "ที่ z=0: Ex=E0 cos(ωt), Ey=-E0 sin(ωt); เมื่อมองย้อนทิศคลื่นสนามหมุนตามเข็มนาฬิกา",
    ),
    (
        "electron-acceleration",
        (11,),
        "สมการอิเล็กตรอนที่ถูกขับ",
        "a=-ω0²r-(e/m)(E+v×B)-(b/m)v โดยประจุอิเล็กตรอนคือ -e",
    ),
    (
        "signed-cyclotron",
        (12,),
        "พารามิเตอร์ไซโคลตรอนมีเครื่องหมาย",
        "Ωc=-eB0/m ในแบบจำลองการสั่นของอิเล็กตรอน; แยกจากขนาดความถี่ |eB0/m|",
    ),
    (
        "left-index",
        (13,),
        "ดัชนีโหมดวงกลมซ้าย",
        "nL²=1+A/(Δ-b), A=Ne²/(mε0), Δ=ω0²-ω², b=eB0ω/m; ใช้ P=-Ner",
    ),
    (
        "right-field",
        (14,),
        "สนามของโหมดวงกลมขวา",
        "ที่ z=0: Ex=E0 cos(ωt), Ey=+E0 sin(ωt); หมุนตรงข้ามโหมด L",
    ),
    ("right-index", (15,), "ดัชนีโหมดวงกลมขวา", "nR²=1+A/(Δ+b); เมื่อกลับสนามแม่เหล็ก nL และ nR สลับกัน"),
    (
        "circular-decomposition",
        (16,),
        "แยกแสงเชิงเส้นเป็นวงกลม",
        "สองโหมดวงกลมตรงข้ามมีแอมพลิจูดองค์ประกอบ E0/2 เท่ากัน ผลรวมเป็น Ex=E0 cosψ และ Ey=0",
    ),
    (
        "rotation-carrier",
        (17, 18),
        "การหมุนกับเฟสพาหะ",
        "φ=π(nL-nR)ℓ/λ โดย +x ไป +y เป็นบวก และ kT=(nL+nR)k/2; มุมหมุนเป็นครึ่งหนึ่งของผลต่างเฟส",
    ),
    (
        "verdet-prefactor",
        (19,),
        "ตัวคูณคงที่เวอร์เดต์",
        "สนามอ่อนให้ V0=e/(2mc), V=V0[(n0²-1)/n0]ω²/(ω0²-ω²)",
    ),
    (
        "glass-verdet",
        (20,),
        "ค่าคงที่เวอร์เดต์ของแก้ว",
        "V=γ[e/(2mc)][(n0²-1)/n0]ω²/(ω0²-ω²); แปลง λ เป็นเมตรก่อนหา ω และระบุ γ ที่ใช้",
    ),
    (
        "rotation-degrees",
        (21,),
        "มุมหมุนจากสนามและความยาว",
        "φ=VℓB ในเรเดียน; คูณ 180/π เมื่อต้องการองศา และคงเครื่องหมายของสนาม",
    ),
]


def main():
    path = ROOT / "otk/knowledge/physics/faraday-effect.json"
    data = (
        json.loads(path.read_text())
        if path.exists()
        else {
            "subject": "ฟิสิกส์",
            "topic": "ปรากฏการณ์ฟาราเดย์",
            "level": "โอลิมปิก (สอวน.)",
            "units": [],
        }
    )
    by_id = {unit["id"]: unit for unit in data["units"]}
    for suffix, numbers, title, statement in UNITS:
        uid = "phys.faraday." + suffix.replace("-", "_")
        if uid not in by_id:
            unit = dict(
                id=uid,
                kind="procedure",
                title=title,
                statement=statement,
                steps=["กำหนดทิศคลื่น ประจุและเครื่องหมายให้ตรงกัน", "ใช้สมการแบบจำลองและตรวจหน่วย"],
                sources=[],
                covered_by=[],
            )
            data["units"].append(unit)
            by_id[uid] = unit
        unit = by_id[uid]
        for number in numbers:
            source = dict(sheet=SOURCE, item=number)
            if source not in unit["sources"]:
                unit["sources"].append(source)
            key = f"phys.tpho2566_q{number:02}"
            if key not in unit["covered_by"]:
                unit["covered_by"].append(key)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")


if __name__ == "__main__":
    main()
