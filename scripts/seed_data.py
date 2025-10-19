from sqlalchemy.orm import Session
from db.postgres import get_db_session
from schemas.database import Material

# Sample materials data
materials = [
    {"name": "Steel", "cost": 5.0},
    {"name": "Aluminum", "cost": 3.0},
    {"name": "Copper", "cost": 7.0},
    {"name": "Plastic", "cost": 2.0},
    {"name": "Glass", "cost": 4.0},
]

def seed_materials():
    db = get_db_session()
    try:
        for material_data in materials:
            material = Material(**material_data)
            db.add(material)
        db.commit()
        print("Successfully seeded materials data")
    except Exception as e:
        print(f"Error seeding data: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_materials()