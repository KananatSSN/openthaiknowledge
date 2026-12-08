"""Idempotently map the reviewed TPhO 2569 heat-engine wave (theory problem 1)."""

from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
SOURCE = "physics/level/upper-secondary/posn-physics/tpho-69-physics/TPhO2026_Theory_Question.pdf"
UNITS = [
    (
        "entropy_balance_efficiency",
        (1,),
        "ประสิทธิภาพเครื่องยนต์ผันกลับได้จากสมดุลเอนโทรปี",
        "ในวัฏจักรผันกลับได้ ΔS ของสารทำงานรวมเป็นศูนย์: Q_H/T_H=Q_C/T_C จึงได้ η=W/Q_H=1−T_C/T_H (อุณหภูมิเป็นเคลวิน)",
    ),
    (
        "carnot_isotherm_work",
        (2, 3),
        "ความร้อนและงานของวัฏจักรคาร์โนต์แก๊สอุดมคติ",
        "ไอโซเทอร์มอล ΔU=0 จึงได้ Q_H=RT_H ln(V_b/V_a) ต่อโมล; งานของแอเดียแบติกสองช่วงหักล้างกัน W=R(T_H−T_C)ln(V_b/V_a)",
    ),
    (
        "finite_speed_piston_power",
        (4, 5, 6),
        "กำลังของเครื่องยนต์ลูกสูบอัตราเร็วจำกัด",
        "ลูกสูบเคลื่อนที่ระยะรวม 2(V_c−V_a)/A ต่อรอบ τ=2(V_c−V_a)/(Av̄); จาก TV^(γ−1) คงตัว V_c=β^(1/(γ−1))V_b จึงได้ P=W/τ=p_aAv̄·f(α,β) และเมื่อ α≫1 กำลังสูงสุดที่ β*=γ, η*=1−1/γ",
    ),
    (
        "endoreversible_power",
        (7, 8),
        "กำลังของเครื่องยนต์ผันกลับได้ภายใน (เคอร์ซอน-อาห์ลบอร์น)",
        "Q_H=k(T_H−T_H′)Δt, Q_C=k(T_C′−T_C)Δt และ Q_C/Q_H=T_C′/T_H′=1−η′ ให้ P=W/(2Δt)=kT_H η′(η−η′)/(4(1−η′)); dP/dη′=0 ให้ η′*=1−√(1−η)=1−√(T_C/T_H)",
    ),
]


def main():
    path = ROOT / "otk/knowledge/physics/finite-time-heat-engines.json"
    data = (
        json.loads(path.read_text())
        if path.exists()
        else dict(subject="ฟิสิกส์", topic="กำลังของเครื่องยนต์ความร้อนในเวลาจำกัด", level="โอลิมปิก (สอวน.)", units=[])
    )
    byid = {u["id"]: u for u in data["units"]}
    for suffix, numbers, title, statement in UNITS:
        uid = "phys.finite_time_engine." + suffix
        if uid not in byid:
            unit = dict(
                id=uid,
                kind="procedure",
                title=title,
                statement=statement,
                steps=[
                    "เขียนความร้อน งาน และเวลาของแต่ละกระบวนการในวัฏจักร",
                    "รวมเป็นกำลังหรือประสิทธิภาพ แล้วหาค่าสูงสุดด้วยอนุพันธ์เมื่อโจทย์ถาม",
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
            key = f"phys.tpho2569_q{n:02}"
            if key not in unit["covered_by"]:
                unit["covered_by"].append(key)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    main()
