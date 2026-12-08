"""Idempotently map the reviewed TPhO 2567 rolling-friction laboratory."""

from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
SOURCE = "physics/level/upper-secondary/posn-physics/tpho-67-physics/TPhO2024_Experiment_Question.pdf"
UNITS = [
    (
        "timing_acceleration",
        (34,),
        "ความเร่งจากการจับเวลาเคลื่อนที่จากหยุดนิ่ง",
        "เคลื่อนที่ระยะ s จากหยุดนิ่งด้วยความเร่งคงตัวในเวลา t: s=at²/2 ให้ a=2s/t̄² โดยใช้เวลาเฉลี่ยหลายครั้งและหน่วยเมตร",
    ),
    (
        "slope_to_epsilon",
        (35, 39),
        "หาพารามิเตอร์รูปทรง ε จากความชันกราฟเส้นตรง",
        "a=g sinθ/(ε+1) (หรือ a≈gθ/(ε+1)−ค่าคงที่ เมื่อมุมเล็ก) กราฟ a กับ sinθ หรือ θ (เรเดียน) มีความชัน g/(ε+1) จึงได้ ε=g/slope−1",
    ),
    (
        "twin_rail_inertia",
        (36,),
        "ผลของรางคู่ต่อพลังงานจลน์การหมุน",
        "ทรงกลมบนรางคู่ห่าง L หมุนรอบแนวจุดสัมผัสที่ห่างจุดศูนย์กลาง h=√(R²−L²/4) ทำให้ v=ωh และ ε=(I/MR²)k² กับ k=R/h; ทรงกลมตันได้ ε=2k²/5",
    ),
    (
        "timing_uncertainty",
        (37, 38),
        "ความคลาดเคลื่อนของเวลาเฉลี่ยและความเร่ง",
        "Δt̄=σ/√N โดย σ หาร N−1; จาก a=2s/t̄² ได้ Δa/a=Δs/s+2Δt̄/t̄ (ผลรวมแบบอนุรักษ์)",
    ),
    (
        "rolling_friction_intercept",
        (40,),
        "หาแรงเสียดทานจากการหมุนจากจุดตัดแกน",
        "a≈g/(ε+1)(θ−k d/R) เส้นตรงตัดแกน θ ที่ θ0=k d/R จึงได้ d/R=θ0/k โดย θ0 เป็นเรเดียน",
    ),
    (
        "extreme_slope_uncertainty",
        (41,),
        "ความคลาดเคลื่อนจากเส้นชันสูงสุดและต่ำสุด",
        "ลากเส้นชันสูงสุดและต่ำสุดที่ผ่านกรอบ error bar คำนวณปริมาณจากแต่ละเส้น แล้วใช้ครึ่งหนึ่งของผลต่างเป็นความคลาดเคลื่อน",
    ),
    (
        "nonparallel_rails",
        (42, 43, 44),
        "สมดุลไม่เสถียรบนรางเอียงไม่ขนาน",
        "รางบรรจบที่จุดกำเนิด กางมุม β โดย sin(β/2)=Δy/(2ℓ); เมื่อ β=2θ ความสูงศูนย์กลางมวลสูงสุดที่ (x_cm/R)tanθ=C=1/√2 กราฟ x_cm กับ 1/tanθ มีความชัน CR",
    ),
]


def main():
    path = ROOT / "otk/knowledge/physics/rolling-friction-twin-rails.json"
    data = (
        json.loads(path.read_text())
        if path.exists()
        else dict(subject="ฟิสิกส์", topic="แรงเสียดทานจากการหมุนบนรางคู่", level="โอลิมปิก (สอวน.)", units=[])
    )
    byid = {u["id"]: u for u in data["units"]}
    for suffix, numbers, title, statement in UNITS:
        uid = "phys.rolling_rails." + suffix
        if uid not in byid:
            unit = dict(
                id=uid,
                kind="procedure",
                title=title,
                statement=statement,
                steps=[
                    "ระบุหน่วยและวิธีอ่านหรือฟิตข้อมูล",
                    "ใช้สมการแบบจำลองและวิธีวิเคราะห์ความไม่แน่นอนที่ระบุ",
                ],
                sources=[],
                covered_by=[],
            )
            data["units"].append(unit)
            byid[uid] = unit
        unit = byid[uid]
        for n in numbers:
            source = dict(sheet=SOURCE, item=n)
            if source not in unit["sources"]:
                unit["sources"].append(source)
            key = f"phys.tpho2567_q{n:02}"
            if key not in unit["covered_by"]:
                unit["covered_by"].append(key)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")


if __name__ == "__main__":
    main()
