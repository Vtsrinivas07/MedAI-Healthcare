"""
Generate realistic demo prescription PDFs for testing.
Run from backend/ directory:
    python scripts/generate_demo_prescriptions.py

Outputs to: backend/demo_prescriptions/
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    import fitz  # PyMuPDF
except ImportError:
    print("Install PyMuPDF: pip install pymupdf")
    sys.exit(1)

OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "demo_prescriptions")
os.makedirs(OUT_DIR, exist_ok=True)

PRESCRIPTIONS = [
    {
        "filename": "prescription_hypertension.pdf",
        "doctor": "Dr. Michael Chen",
        "qualification": "MBBS, MD, DM (Cardiology)",
        "hospital": "MedAI Heart Care Centre, Amaravati",
        "patient": "Ravi Kumar",
        "age": "45 years",
        "date": "05/05/2026",
        "diagnosis": "Essential Hypertension (Stage 1)",
        "medicines": [
            ("Amlodipine 5mg", "Once daily (morning)", "30 days", "Take after breakfast"),
            ("Telmisartan 40mg", "Once daily (morning)", "30 days", "Take on empty stomach"),
            ("Aspirin 75mg", "Once daily (night)", "30 days", "Take after dinner"),
        ],
        "lab_tests": ["CBC", "Lipid Profile", "Serum Creatinine", "ECG", "Urine Routine"],
        "dietary": "Low sodium diet (<2g/day). Avoid pickles, processed foods. DASH diet recommended.",
        "notes": "Monitor BP daily. Target: <130/80 mmHg. Follow up in 4 weeks.",
    },
    {
        "filename": "prescription_diabetes.pdf",
        "doctor": "Dr. Aisha Patel",
        "qualification": "MBBS, MD (Internal Medicine)",
        "hospital": "MedAI Diabetes & Wellness Clinic, Amaravati",
        "patient": "Sunita Reddy",
        "age": "52 years",
        "date": "04/05/2026",
        "diagnosis": "Type 2 Diabetes Mellitus (HbA1c: 8.2%)",
        "medicines": [
            ("Metformin 500mg", "Twice daily", "90 days", "Take with meals"),
            ("Glimepiride 1mg", "Once daily (morning)", "90 days", "Take 30 min before breakfast"),
            ("Vitamin D3 60000 IU", "Once weekly", "8 weeks", "Take with milk"),
        ],
        "lab_tests": ["HbA1c", "Fasting Blood Sugar", "Post-Prandial Blood Sugar", "Kidney Function Test", "Urine Microalbumin"],
        "dietary": "Low glycaemic index diet. Avoid sugar, white rice, maida. Small frequent meals.",
        "notes": "Check blood sugar daily (fasting & PP). Target HbA1c <7%. Review in 3 months.",
    },
    {
        "filename": "prescription_respiratory.pdf",
        "doctor": "Dr. Sofia Martinez",
        "qualification": "MBBS, MD (Pulmonology), FCCP",
        "hospital": "MedAI Chest & Respiratory Clinic, Amaravati",
        "patient": "Arjun Sharma",
        "age": "34 years",
        "date": "03/05/2026",
        "diagnosis": "Acute Bronchitis with Mild Asthma",
        "medicines": [
            ("Salbutamol Inhaler 100mcg", "2 puffs every 6 hours", "7 days", "Use spacer device"),
            ("Budesonide Inhaler 200mcg", "1 puff twice daily", "30 days", "Rinse mouth after use"),
            ("Montelukast 10mg", "Once daily (night)", "30 days", "Take at bedtime"),
            ("Azithromycin 500mg", "Once daily", "5 days", "Take on empty stomach"),
        ],
        "lab_tests": ["Chest X-Ray", "Spirometry", "Sputum Culture", "CBC with Differential"],
        "dietary": "Warm fluids. Avoid cold drinks and ice cream. Steam inhalation twice daily.",
        "notes": "Avoid triggers (dust, smoke, cold air). Use inhaler before exercise. Emergency: if breathlessness worsens, visit ER.",
    },
    {
        "filename": "prescription_skin.pdf",
        "doctor": "Dr. Priya Sharma",
        "qualification": "MBBS, MD (Dermatology)",
        "hospital": "MedAI Skin & Cosmetic Clinic, Amaravati",
        "patient": "Meera Nair",
        "age": "28 years",
        "date": "02/05/2026",
        "diagnosis": "Atopic Dermatitis (Eczema) - Moderate",
        "medicines": [
            ("Cetirizine 10mg", "Once daily (night)", "14 days", "May cause drowsiness"),
            ("Betamethasone 0.1% Cream", "Apply twice daily on affected area", "14 days", "Thin layer only"),
            ("Moisturising Lotion (Cetaphil)", "Apply 3-4 times daily", "Ongoing", "Apply on damp skin"),
            ("Hydroxyzine 25mg", "Once at bedtime", "7 days", "For severe itching at night"),
        ],
        "lab_tests": ["IgE Levels", "Patch Test", "Skin Biopsy (if no improvement)"],
        "dietary": "Avoid dairy, eggs, nuts if allergic. Use fragrance-free soaps. Wear cotton clothing.",
        "notes": "Avoid scratching. Keep nails short. Use lukewarm water for bathing. Review in 2 weeks.",
    },
    {
        "filename": "prescription_fever_infection.pdf",
        "doctor": "Dr. Aisha Patel",
        "qualification": "MBBS, MD (Internal Medicine)",
        "hospital": "MedAI General OPD, Amaravati",
        "patient": "Vikram Singh",
        "age": "29 years",
        "date": "06/05/2026",
        "diagnosis": "Viral Fever with Upper Respiratory Tract Infection",
        "medicines": [
            ("Paracetamol 650mg", "Three times daily", "5 days", "Take after food"),
            ("Cetirizine 10mg", "Once daily (night)", "5 days", "For runny nose"),
            ("Amoxicillin 500mg", "Three times daily", "7 days", "Complete full course"),
            ("ORS Sachets", "After every loose stool", "As needed", "Mix in 200ml water"),
        ],
        "lab_tests": ["CBC", "Dengue NS1 Antigen", "Malaria Antigen", "Urine Routine"],
        "dietary": "Plenty of fluids (3L/day). Light diet — khichdi, dal, rice. Avoid oily/spicy food.",
        "notes": "Rest for 3 days. If fever >103°F or persists beyond 5 days, revisit immediately.",
    },
]


def draw_prescription(doc, rx):
    page = doc.new_page(width=595, height=842)  # A4

    # ── Header ──────────────────────────────────────────────────────────
    page.draw_rect(fitz.Rect(0, 0, 595, 110), color=None, fill=(0.08, 0.35, 0.65))
    page.insert_text((30, 35), rx["doctor"], fontsize=18, color=(1, 1, 1), fontname="helv")
    page.insert_text((30, 55), rx["qualification"], fontsize=10, color=(0.8, 0.9, 1), fontname="helv")
    page.insert_text((30, 72), rx["hospital"], fontsize=9, color=(0.7, 0.85, 1), fontname="helv")

    # MedAI logo text top-right
    page.insert_text((460, 40), "MedAI", fontsize=20, color=(1, 1, 1), fontname="helv")
    page.insert_text((455, 58), "Healthcare", fontsize=9, color=(0.8, 0.9, 1), fontname="helv")

    # ── Patient Info ─────────────────────────────────────────────────────
    y = 125
    page.draw_rect(fitz.Rect(20, y, 575, y + 55), color=(0.85, 0.9, 0.95), fill=(0.95, 0.97, 1), width=0.5)
    page.insert_text((30, y + 16), f"Patient: {rx['patient']}", fontsize=11, color=(0.1, 0.1, 0.1), fontname="helv")
    page.insert_text((30, y + 32), f"Age: {rx['age']}", fontsize=10, color=(0.3, 0.3, 0.3), fontname="helv")
    page.insert_text((300, y + 16), f"Date: {rx['date']}", fontsize=10, color=(0.3, 0.3, 0.3), fontname="helv")
    page.insert_text((300, y + 32), f"Reg No: MED-{rx['date'].replace('/', '')[:6]}", fontsize=10, color=(0.3, 0.3, 0.3), fontname="helv")

    # ── Diagnosis ────────────────────────────────────────────────────────
    y += 70
    page.insert_text((30, y), "DIAGNOSIS:", fontsize=10, color=(0.08, 0.35, 0.65), fontname="helv")
    page.insert_text((110, y), rx["diagnosis"], fontsize=11, color=(0.1, 0.1, 0.1), fontname="helv")
    page.draw_line((30, y + 5), (565, y + 5), color=(0.85, 0.85, 0.85), width=0.5)

    # ── Rx Symbol ────────────────────────────────────────────────────────
    y += 22
    page.insert_text((30, y), "Rx", fontsize=22, color=(0.08, 0.35, 0.65), fontname="helv")

    # ── Medicines ────────────────────────────────────────────────────────
    y += 10
    for i, (name, freq, dur, instr) in enumerate(rx["medicines"], 1):
        y += 28
        page.draw_rect(fitz.Rect(20, y - 18, 575, y + 14), color=None,
                       fill=(0.97, 0.97, 1) if i % 2 == 0 else (1, 1, 1))
        page.insert_text((30, y - 4), f"{i}. {name}", fontsize=11, color=(0.05, 0.05, 0.05), fontname="helv")
        page.insert_text((50, y + 10), f"Dose: {freq}  |  Duration: {dur}  |  {instr}",
                         fontsize=9, color=(0.4, 0.4, 0.4), fontname="helv")

    # ── Lab Tests ────────────────────────────────────────────────────────
    y += 40
    page.draw_line((30, y), (565, y), color=(0.85, 0.85, 0.85), width=0.5)
    y += 14
    page.insert_text((30, y), "INVESTIGATIONS:", fontsize=10, color=(0.08, 0.35, 0.65), fontname="helv")
    y += 16
    tests_str = "  •  ".join(rx["lab_tests"])
    # Word-wrap if long
    if len(tests_str) > 80:
        mid = len(rx["lab_tests"]) // 2
        page.insert_text((40, y), "  •  ".join(rx["lab_tests"][:mid]), fontsize=9, color=(0.2, 0.2, 0.2), fontname="helv")
        y += 14
        page.insert_text((40, y), "  •  ".join(rx["lab_tests"][mid:]), fontsize=9, color=(0.2, 0.2, 0.2), fontname="helv")
    else:
        page.insert_text((40, y), tests_str, fontsize=9, color=(0.2, 0.2, 0.2), fontname="helv")

    # ── Dietary Advice ───────────────────────────────────────────────────
    y += 30
    page.draw_line((30, y), (565, y), color=(0.85, 0.85, 0.85), width=0.5)
    y += 14
    page.insert_text((30, y), "DIETARY ADVICE:", fontsize=10, color=(0.08, 0.35, 0.65), fontname="helv")
    y += 16
    # Simple word wrap at ~90 chars
    words = rx["dietary"].split()
    line, lines = "", []
    for w in words:
        if len(line) + len(w) + 1 > 90:
            lines.append(line)
            line = w
        else:
            line = (line + " " + w).strip()
    if line:
        lines.append(line)
    for ln in lines:
        page.insert_text((40, y), ln, fontsize=9, color=(0.2, 0.2, 0.2), fontname="helv")
        y += 13

    # ── Notes ────────────────────────────────────────────────────────────
    y += 10
    page.draw_rect(fitz.Rect(20, y, 575, y + 40), color=(0.9, 0.95, 1), fill=(0.95, 0.98, 1), width=0.5)
    page.insert_text((30, y + 14), "NOTE:", fontsize=9, color=(0.08, 0.35, 0.65), fontname="helv")
    page.insert_text((70, y + 14), rx["notes"], fontsize=9, color=(0.2, 0.2, 0.2), fontname="helv")

    # ── Footer ───────────────────────────────────────────────────────────
    page.draw_line((30, 800), (565, 800), color=(0.7, 0.7, 0.7), width=0.5)
    page.insert_text((30, 815), "Doctor's Signature: ___________________",
                     fontsize=9, color=(0.4, 0.4, 0.4), fontname="helv")
    page.insert_text((350, 815), "MedAI Healthcare Platform  |  medai.health",
                     fontsize=8, color=(0.6, 0.6, 0.6), fontname="helv")


def main():
    for rx in PRESCRIPTIONS:
        doc = fitz.open()
        draw_prescription(doc, rx)
        out_path = os.path.join(OUT_DIR, rx["filename"])
        doc.save(out_path)
        doc.close()
        print(f"  ✓ {rx['filename']}")

    print(f"\nAll {len(PRESCRIPTIONS)} prescriptions saved to: {OUT_DIR}")
    print("\nFiles:")
    for rx in PRESCRIPTIONS:
        print(f"  • {rx['filename']}  ({rx['diagnosis']})")


if __name__ == "__main__":
    main()
