"""
Seed demo pharmacy products into MongoDB Atlas.
Run from backend/ directory:
    python scripts/seed_products.py
"""
import asyncio, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from dotenv import load_dotenv
load_dotenv(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '.env'))

from datetime import datetime
from config.database import connect_db, get_database

PRODUCTS = [
    # ── Medicines ──────────────────────────────────────────────────────
    {"name": "Paracetamol 500mg", "category": "medicines", "price": 25, "original_price": 30,
     "manufacturer": "Cipla", "description": "Fever & pain relief. 10 tablets per strip.",
     "dosage_form": "Tablet", "strength": "500mg", "pack_size": "10 tablets",
     "requires_prescription": False, "health_concern": "immunity", "rating": 4.8, "reviews_count": 1240},

    {"name": "Amoxicillin 500mg", "category": "medicines", "price": 85, "original_price": 100,
     "manufacturer": "Sun Pharma", "description": "Broad-spectrum antibiotic for bacterial infections.",
     "dosage_form": "Capsule", "strength": "500mg", "pack_size": "10 capsules",
     "requires_prescription": True, "health_concern": "immunity", "rating": 4.6, "reviews_count": 890},

    {"name": "Metformin 500mg", "category": "medicines", "price": 45, "original_price": 55,
     "manufacturer": "USV", "description": "Type 2 diabetes management. Controls blood sugar levels.",
     "dosage_form": "Tablet", "strength": "500mg", "pack_size": "20 tablets",
     "requires_prescription": True, "health_concern": "diabetes", "rating": 4.7, "reviews_count": 2100},

    {"name": "Amlodipine 5mg", "category": "medicines", "price": 38, "original_price": 45,
     "manufacturer": "Torrent Pharma", "description": "Calcium channel blocker for hypertension & angina.",
     "dosage_form": "Tablet", "strength": "5mg", "pack_size": "10 tablets",
     "requires_prescription": True, "health_concern": "heart", "rating": 4.5, "reviews_count": 760},

    {"name": "Cetirizine 10mg", "category": "medicines", "price": 22, "original_price": 28,
     "manufacturer": "Mankind Pharma", "description": "Antihistamine for allergies, runny nose & itching.",
     "dosage_form": "Tablet", "strength": "10mg", "pack_size": "10 tablets",
     "requires_prescription": False, "health_concern": "immunity", "rating": 4.6, "reviews_count": 980},

    {"name": "Pantoprazole 40mg", "category": "medicines", "price": 55, "original_price": 65,
     "manufacturer": "Alkem Labs", "description": "Proton pump inhibitor for acidity & GERD.",
     "dosage_form": "Tablet", "strength": "40mg", "pack_size": "15 tablets",
     "requires_prescription": False, "health_concern": "immunity", "rating": 4.4, "reviews_count": 1450},

    {"name": "Azithromycin 500mg", "category": "medicines", "price": 95, "original_price": 115,
     "manufacturer": "Cipla", "description": "Antibiotic for respiratory & skin infections.",
     "dosage_form": "Tablet", "strength": "500mg", "pack_size": "3 tablets",
     "requires_prescription": True, "health_concern": "immunity", "rating": 4.7, "reviews_count": 670},

    {"name": "Montelukast 10mg", "category": "medicines", "price": 72, "original_price": 85,
     "manufacturer": "Dr. Reddy's", "description": "Leukotriene receptor antagonist for asthma & allergies.",
     "dosage_form": "Tablet", "strength": "10mg", "pack_size": "10 tablets",
     "requires_prescription": True, "health_concern": "immunity", "rating": 4.5, "reviews_count": 540},

    # ── Vitamins & Supplements ─────────────────────────────────────────
    {"name": "Vitamin D3 60000 IU", "category": "vitamins", "price": 120, "original_price": 150,
     "manufacturer": "Mankind Pharma", "description": "Weekly dose for Vitamin D deficiency. Bone & immunity support.",
     "dosage_form": "Capsule", "strength": "60000 IU", "pack_size": "4 capsules",
     "requires_prescription": False, "health_concern": "bone", "rating": 4.8, "reviews_count": 3200},

    {"name": "Vitamin C 500mg + Zinc", "category": "vitamins", "price": 180, "original_price": 220,
     "manufacturer": "Himalaya", "description": "Immunity booster with antioxidant properties.",
     "dosage_form": "Effervescent Tablet", "strength": "500mg", "pack_size": "20 tablets",
     "requires_prescription": False, "health_concern": "immunity", "rating": 4.7, "reviews_count": 2800},

    {"name": "Omega-3 Fish Oil 1000mg", "category": "vitamins", "price": 350, "original_price": 420,
     "manufacturer": "HealthKart", "description": "Heart health, brain function & joint support.",
     "dosage_form": "Softgel", "strength": "1000mg", "pack_size": "60 softgels",
     "requires_prescription": False, "health_concern": "heart", "rating": 4.6, "reviews_count": 1900},

    {"name": "Multivitamin Daily", "category": "vitamins", "price": 299, "original_price": 380,
     "manufacturer": "Revital", "description": "Complete daily nutrition with 23 vitamins & minerals.",
     "dosage_form": "Tablet", "strength": "Multi", "pack_size": "30 tablets",
     "requires_prescription": False, "health_concern": "immunity", "rating": 4.5, "reviews_count": 4100},

    {"name": "Calcium + Vitamin D3", "category": "vitamins", "price": 195, "original_price": 240,
     "manufacturer": "Shelcal", "description": "Bone strength & calcium deficiency supplement.",
     "dosage_form": "Tablet", "strength": "500mg + 250 IU", "pack_size": "30 tablets",
     "requires_prescription": False, "health_concern": "bone", "rating": 4.7, "reviews_count": 2300},

    {"name": "Iron + Folic Acid", "category": "vitamins", "price": 85, "original_price": 100,
     "manufacturer": "Feronia", "description": "Treats iron deficiency anaemia. Essential during pregnancy.",
     "dosage_form": "Tablet", "strength": "100mg + 1.5mg", "pack_size": "30 tablets",
     "requires_prescription": False, "health_concern": "immunity", "rating": 4.6, "reviews_count": 1600},

    # ── Medical Devices ────────────────────────────────────────────────
    {"name": "Digital Thermometer", "category": "medical_devices", "price": 199, "original_price": 250,
     "manufacturer": "Dr. Morepen", "description": "Fast & accurate digital thermometer. 60-second reading.",
     "dosage_form": None, "strength": None, "pack_size": "1 unit",
     "requires_prescription": False, "health_concern": "immunity", "rating": 4.5, "reviews_count": 5600},

    {"name": "Blood Pressure Monitor", "category": "medical_devices", "price": 1299, "original_price": 1599,
     "manufacturer": "Omron", "description": "Automatic upper arm BP monitor with memory function.",
     "dosage_form": None, "strength": None, "pack_size": "1 unit",
     "requires_prescription": False, "health_concern": "heart", "rating": 4.8, "reviews_count": 3400},

    {"name": "Glucometer Kit", "category": "medical_devices", "price": 799, "original_price": 999,
     "manufacturer": "Accu-Chek", "description": "Blood glucose monitoring system with 10 test strips.",
     "dosage_form": None, "strength": None, "pack_size": "1 kit",
     "requires_prescription": False, "health_concern": "diabetes", "rating": 4.7, "reviews_count": 2800},

    {"name": "Pulse Oximeter", "category": "medical_devices", "price": 599, "original_price": 799,
     "manufacturer": "BPL Medical", "description": "Fingertip SpO2 & pulse rate monitor.",
     "dosage_form": None, "strength": None, "pack_size": "1 unit",
     "requires_prescription": False, "health_concern": "heart", "rating": 4.6, "reviews_count": 4200},

    # ── Diet & Nutrition ───────────────────────────────────────────────
    {"name": "Whey Protein Chocolate 1kg", "category": "diet_nutrition", "price": 1299, "original_price": 1599,
     "manufacturer": "MuscleBlaze", "description": "25g protein per serving. Post-workout recovery.",
     "dosage_form": "Powder", "strength": "25g protein/serving", "pack_size": "1 kg",
     "requires_prescription": False, "health_concern": "immunity", "rating": 4.5, "reviews_count": 6700},

    {"name": "Diabetic Nutrition Shake", "category": "diet_nutrition", "price": 850, "original_price": 1050,
     "manufacturer": "Ensure Diabetes Care", "description": "Low glycaemic index nutrition for diabetics.",
     "dosage_form": "Powder", "strength": "400g", "pack_size": "400g",
     "requires_prescription": False, "health_concern": "diabetes", "rating": 4.4, "reviews_count": 1200},

    # ── Personal Care ──────────────────────────────────────────────────
    {"name": "Betadine Antiseptic Solution", "category": "personal_care", "price": 85, "original_price": 100,
     "manufacturer": "Win-Medicare", "description": "Povidone-iodine antiseptic for wound care.",
     "dosage_form": "Solution", "strength": "10%", "pack_size": "100ml",
     "requires_prescription": False, "health_concern": "immunity", "rating": 4.7, "reviews_count": 3100},

    {"name": "Cetaphil Moisturising Lotion", "category": "personal_care", "price": 399, "original_price": 480,
     "manufacturer": "Galderma", "description": "Gentle moisturiser for dry & sensitive skin.",
     "dosage_form": "Lotion", "strength": None, "pack_size": "250ml",
     "requires_prescription": False, "health_concern": "immunity", "rating": 4.8, "reviews_count": 5400},

    # ── Ayurveda ───────────────────────────────────────────────────────
    {"name": "Ashwagandha 500mg", "category": "ayurveda", "price": 249, "original_price": 299,
     "manufacturer": "Himalaya", "description": "Adaptogen for stress relief, energy & immunity.",
     "dosage_form": "Capsule", "strength": "500mg", "pack_size": "60 capsules",
     "requires_prescription": False, "health_concern": "mental", "rating": 4.6, "reviews_count": 4800},

    {"name": "Triphala Churna", "category": "ayurveda", "price": 120, "original_price": 150,
     "manufacturer": "Dabur", "description": "Digestive health & detox. Traditional Ayurvedic formula.",
     "dosage_form": "Powder", "strength": "500mg", "pack_size": "100g",
     "requires_prescription": False, "health_concern": "immunity", "rating": 4.4, "reviews_count": 2100},

    # ── Fitness & Wellness ─────────────────────────────────────────────
    {"name": "Glucosamine + Chondroitin", "category": "fitness", "price": 450, "original_price": 550,
     "manufacturer": "Himalaya", "description": "Joint health supplement for cartilage support.",
     "dosage_form": "Tablet", "strength": "500mg + 400mg", "pack_size": "60 tablets",
     "requires_prescription": False, "health_concern": "bone", "rating": 4.5, "reviews_count": 1700},

    {"name": "Melatonin 5mg", "category": "fitness", "price": 299, "original_price": 360,
     "manufacturer": "NOW Foods", "description": "Natural sleep aid. Regulates sleep-wake cycle.",
     "dosage_form": "Tablet", "strength": "5mg", "pack_size": "60 tablets",
     "requires_prescription": False, "health_concern": "mental", "rating": 4.6, "reviews_count": 2900},
]


async def seed():
    await connect_db()
    db = get_database()

    # Check existing count
    existing = await db.products.count_documents({})
    if existing > 0:
        print(f"  {existing} products already exist. Clearing and re-seeding...")
        await db.products.delete_many({})

    now = datetime.utcnow()
    docs = []
    for p in PRODUCTS:
        docs.append({
            **p,
            "in_stock": True,
            "stock": 100,
            "image_url": None,
            "created_at": now,
            "updated_at": now,
        })

    result = await db.products.insert_many(docs)
    print(f"\n  ✓ Inserted {len(result.inserted_ids)} products into Atlas")

    # Print summary by category
    from collections import Counter
    cats = Counter(p["category"] for p in PRODUCTS)
    for cat, count in sorted(cats.items()):
        print(f"    {cat}: {count} products")


if __name__ == "__main__":
    asyncio.run(seed())
