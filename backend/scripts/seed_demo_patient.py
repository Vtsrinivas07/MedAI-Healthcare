"""
Seed a demo patient account with realistic health data.
Run from backend/ directory:
    python scripts/seed_demo_patient.py

Demo patient credentials:
  Email:    patient@medai.com
  Password: Patient@123
"""
import asyncio, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from dotenv import load_dotenv
load_dotenv(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '.env'))

import bcrypt
from datetime import datetime, timedelta
from config.database import connect_db, get_database

# ── helpers ──────────────────────────────────────────────────────────────────
def hp(pw): return bcrypt.hashpw(pw.encode(), bcrypt.gensalt()).decode()
def days_ago(n): return datetime.utcnow() - timedelta(days=n)
def days_from_now(n): return datetime.utcnow() + timedelta(days=n)

async def seed():
    await connect_db()
    db = get_database()

    # ── 1. Patient user ───────────────────────────────────────────────────────
    email = "patient@medai.com"
    existing = await db.users.find_one({"email": email})
    if existing:
        await db.users.delete_one({"email": email})
        print("  ↻ Removed old demo patient")

    user_doc = {
        "email": email,
        "name": "Arjun Mehta",
        "password_hash": hp("Patient@123"),
        "role": "patient",
        "mobile": "+91-9876500001",
        "location": "Amaravati, Andhra Pradesh",
        "gender": "male",
        "date_of_birth": datetime(1992, 6, 15),
        "height": 175.0,
        "weight": 72.0,
        "health_profile": {
            "age": "32",
            "height": "175",
            "weight": "72",
            "bloodType": "B+",
            "allergies": "Penicillin",
            "chronicConditions": "Mild Hypertension",
            "heartRate": "78",
            "bloodPressureSystolic": "128",
            "bloodPressureDiastolic": "82",
            "lastCheckup": "2026-04-10",
        },
        "is_active": True,
        "created_at": days_ago(180),
        "updated_at": datetime.utcnow(),
    }
    result = await db.users.insert_one(user_doc)
    uid = str(result.inserted_id)
    print(f"  ✓ Created patient: {email}  id={uid}")

    # ── 2. Health logs (14 days of vitals) ────────────────────────────────────
    await db.health_logs.delete_many({"user_id": uid})
    import random
    random.seed(42)

    health_logs = []
    for i in range(14):
        d = days_ago(13 - i)
        health_logs.append({
            "user_id": uid,
            "date": d,
            "vital_signs": {
                "blood_pressure_systolic":  random.randint(122, 135),
                "blood_pressure_diastolic": random.randint(78, 88),
                "blood_sugar":  random.randint(95, 115),
                "heart_rate":   random.randint(70, 85),
                "weight":       round(72.0 + random.uniform(-0.5, 0.5), 1),
                "temperature":  round(36.5 + random.uniform(0, 0.8), 1),
                "oxygen_saturation": random.randint(97, 99),
            },
            "symptoms": [],
            "mood": random.choice(["good", "great", "okay", "good", "good"]),
            "notes": random.choice([
                "Feeling well today.",
                "Slight headache in the morning.",
                "Good energy levels.",
                "Took morning walk.",
                "Mild fatigue after work.",
                "",
            ]),
            "created_at": d,
            "updated_at": d,
        })
    await db.health_logs.insert_many(health_logs)
    print(f"  ✓ Inserted {len(health_logs)} health logs")

    # ── 3. Prescriptions ──────────────────────────────────────────────────────
    await db.prescriptions.delete_many({"patient_id": uid})
    prescriptions = [
        {
            "patient_id": uid,
            "doctor_id": "demo",
            "patient_name": "Arjun Mehta",
            "doctor_name": "Dr. Michael Chen",
            "diagnosis": "Essential Hypertension (Stage 1)",
            "medicines": [
                {"name": "Amlodipine 5mg", "dosage": "5mg", "frequency": "once daily", "duration": "90 days", "times": ["08:00"], "instructions": "Take after breakfast"},
                {"name": "Telmisartan 40mg", "dosage": "40mg", "frequency": "once daily", "duration": "90 days", "times": ["08:00"], "instructions": "Take on empty stomach"},
                {"name": "Aspirin 75mg", "dosage": "75mg", "frequency": "once daily", "duration": "90 days", "times": ["21:00"], "instructions": "Take after dinner"},
            ],
            "lab_tests": ["CBC", "Lipid Profile", "Serum Creatinine", "ECG"],
            "dietary_advice": "Low sodium diet. Avoid pickles and processed foods. DASH diet recommended.",
            "notes": "Monitor BP daily. Target: <130/80 mmHg. Follow up in 4 weeks.",
            "date": days_ago(10),
            "status": "active",
            "source": "doctor",
        },
        {
            "patient_id": uid,
            "doctor_id": "demo",
            "patient_name": "Arjun Mehta",
            "doctor_name": "Dr. Aisha Patel",
            "diagnosis": "Viral Fever with URTI",
            "medicines": [
                {"name": "Paracetamol 650mg", "dosage": "650mg", "frequency": "three times daily", "duration": "5 days", "times": ["08:00", "14:00", "21:00"], "instructions": "Take after food"},
                {"name": "Cetirizine 10mg", "dosage": "10mg", "frequency": "once daily", "duration": "5 days", "times": ["21:00"], "instructions": "For runny nose"},
            ],
            "lab_tests": ["CBC", "Dengue NS1 Antigen"],
            "dietary_advice": "Plenty of fluids. Light diet. Avoid cold drinks.",
            "notes": "Rest for 3 days. Revisit if fever persists beyond 5 days.",
            "date": days_ago(45),
            "status": "completed",
            "source": "doctor",
        },
        {
            "patient_id": uid,
            "doctor_id": "demo",
            "patient_name": "Arjun Mehta",
            "doctor_name": "Dr. Priya Sharma",
            "diagnosis": "Allergic Dermatitis",
            "medicines": [
                {"name": "Cetirizine 10mg", "dosage": "10mg", "frequency": "once daily", "duration": "14 days", "times": ["21:00"], "instructions": "May cause drowsiness"},
                {"name": "Betamethasone Cream 0.1%", "dosage": "thin layer", "frequency": "twice daily", "duration": "14 days", "times": ["08:00", "21:00"], "instructions": "Apply on affected area only"},
            ],
            "lab_tests": ["IgE Levels", "Patch Test"],
            "dietary_advice": "Avoid dairy and eggs if allergic. Use fragrance-free soaps.",
            "notes": "Avoid scratching. Use lukewarm water for bathing. Review in 2 weeks.",
            "date": days_ago(90),
            "status": "completed",
            "source": "doctor",
        },
    ]
    await db.prescriptions.insert_many(prescriptions)
    print(f"  ✓ Inserted {len(prescriptions)} prescriptions")

    # ── 4. Medicine reminders ─────────────────────────────────────────────────
    await db.medicine_reminders.delete_many({"user_id": uid})
    from datetime import time as dt_time
    reminders = [
        {
            "user_id": uid,
            "medicine_name": "Amlodipine 5mg",
            "dosage": "5mg",
            "frequency": "daily",
            "times": [dt_time(8, 0)],
            "start_date": days_ago(10),
            "end_date": days_from_now(80),
            "notes": "Take after breakfast",
            "is_active": True,
            "created_at": days_ago(10),
            "updated_at": days_ago(10),
        },
        {
            "user_id": uid,
            "medicine_name": "Telmisartan 40mg",
            "dosage": "40mg",
            "frequency": "daily",
            "times": [dt_time(8, 0)],
            "start_date": days_ago(10),
            "end_date": days_from_now(80),
            "notes": "Take on empty stomach",
            "is_active": True,
            "created_at": days_ago(10),
            "updated_at": days_ago(10),
        },
        {
            "user_id": uid,
            "medicine_name": "Aspirin 75mg",
            "dosage": "75mg",
            "frequency": "daily",
            "times": [dt_time(21, 0)],
            "start_date": days_ago(10),
            "end_date": days_from_now(80),
            "notes": "Take after dinner",
            "is_active": True,
            "created_at": days_ago(10),
            "updated_at": days_ago(10),
        },
        {
            "user_id": uid,
            "medicine_name": "Vitamin D3 60000 IU",
            "dosage": "60000 IU",
            "frequency": "weekly",
            "times": [dt_time(9, 0)],
            "start_date": days_ago(30),
            "end_date": days_from_now(30),
            "notes": "Take with milk on Sunday",
            "is_active": True,
            "created_at": days_ago(30),
            "updated_at": days_ago(30),
        },
    ]
    await db.medicine_reminders.insert_many(reminders)
    print(f"  ✓ Inserted {len(reminders)} medicine reminders")

    # ── 5. Lab test bookings ──────────────────────────────────────────────────
    await db.lab_test_bookings.delete_many({"user_id": uid})
    lab_bookings = [
        {
            "user_id": uid,
            "test_names": ["CBC", "Lipid Profile", "Serum Creatinine"],
            "test_ids": ["cbc", "lipid", "creatinine"],
            "total_price": 850,
            "scheduled_date": days_from_now(3),
            "scheduled_time": "09:00",
            "collection_type": "home",
            "address": "Flat 4B, Green Valley Apartments, Amaravati",
            "contact_number": "+91-9876500001",
            "status": "pending",
            "payment_status": "pending",
            "created_at": days_ago(1),
        },
        {
            "user_id": uid,
            "test_names": ["CBC", "Dengue NS1 Antigen"],
            "test_ids": ["cbc", "dengue"],
            "total_price": 650,
            "scheduled_date": days_ago(44),
            "scheduled_time": "08:30",
            "collection_type": "home",
            "address": "Flat 4B, Green Valley Apartments, Amaravati",
            "contact_number": "+91-9876500001",
            "status": "completed",
            "payment_status": "paid",
            "created_at": days_ago(45),
        },
    ]
    await db.lab_test_bookings.insert_many(lab_bookings)
    print(f"  ✓ Inserted {len(lab_bookings)} lab bookings")

    # ── 6. Orders (pharmacy) ──────────────────────────────────────────────────
    await db.orders.delete_many({"user_id": uid})
    orders = [
        {
            "user_id": uid,
            "order_number": "ORD-2026-0501",
            "items": [
                {"product_name": "Amlodipine 5mg", "quantity": 3, "price": 38},
                {"product_name": "Telmisartan 40mg", "quantity": 3, "price": 52},
                {"product_name": "Aspirin 75mg", "quantity": 3, "price": 28},
            ],
            "total_amount": 354,
            "shipping_address": {"address": "Flat 4B, Green Valley Apartments", "city": "Amaravati", "pincode": "522503", "phone": "+91-9876500001"},
            "payment_method": "cod",
            "status": "delivered",
            "requires_prescription": True,
            "created_at": days_ago(9),
            "updated_at": days_ago(7),
        },
        {
            "user_id": uid,
            "order_number": "ORD-2026-0412",
            "items": [
                {"product_name": "Vitamin D3 60000 IU", "quantity": 2, "price": 120},
                {"product_name": "Omega-3 Fish Oil 1000mg", "quantity": 1, "price": 350},
            ],
            "total_amount": 590,
            "shipping_address": {"address": "Flat 4B, Green Valley Apartments", "city": "Amaravati", "pincode": "522503", "phone": "+91-9876500001"},
            "payment_method": "cod",
            "status": "delivered",
            "requires_prescription": False,
            "created_at": days_ago(24),
            "updated_at": days_ago(22),
        },
    ]
    await db.orders.insert_many(orders)
    print(f"  ✓ Inserted {len(orders)} orders")

    # ── 7. Consultations ──────────────────────────────────────────────────────
    await db.consultations.delete_many({"user_id": uid})
    consultations = [
        {
            "user_id": uid,
            "doctor_name": "Dr. Michael Chen",
            "doctor_id": "demo",
            "specialization": "Cardiologist",
            "consultation_type": "in-person",
            "status": "completed",
            "date": days_ago(10).strftime("%Y-%m-%d"),
            "time": "10:00",
            "chief_complaint": "High blood pressure follow-up",
            "notes": "BP: 132/84. Started Amlodipine 5mg. Lifestyle changes advised.",
            "fee": 1200,
            "created_at": days_ago(12),
            "updated_at": days_ago(10),
        },
        {
            "user_id": uid,
            "doctor_name": "Dr. Aisha Patel",
            "doctor_id": "demo",
            "specialization": "General Physician",
            "consultation_type": "telemedicine",
            "status": "scheduled",
            "date": days_from_now(5).strftime("%Y-%m-%d"),
            "time": "11:00",
            "chief_complaint": "BP review and general checkup",
            "notes": "Follow-up for hypertension management.",
            "fee": 500,
            "created_at": days_ago(2),
            "updated_at": days_ago(2),
        },
    ]
    await db.consultations.insert_many(consultations)
    print(f"  ✓ Inserted {len(consultations)} consultations")

    print(f"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Demo Patient Ready
  Email:    patient@medai.com
  Password: Patient@123
  Name:     Arjun Mehta
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Data seeded:
  • 14 days of health vitals
  • 3 prescriptions (1 active, 2 completed)
  • 4 medicine reminders (3 active BP meds + Vitamin D)
  • 2 lab bookings (1 upcoming, 1 completed)
  • 2 pharmacy orders (both delivered)
  • 2 consultations (1 completed, 1 scheduled)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━""")


if __name__ == "__main__":
    asyncio.run(seed())
