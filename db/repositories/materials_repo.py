from typing import List, Dict
from sqlalchemy.orm import Session
from schemas.database import Material

class MaterialsRepository:
    def __init__(self, db: Session):
        self.db = db
    
    async def get_costs(self, materials: List[str]) -> Dict[str, float]:
        """
        Get costs for a list of materials
        """
        results = self.db.query(Material).filter(Material.name.in_(materials)).all()
        return {material.name: material.cost for material in results}
    
    async def update_cost(self, material_name: str, new_cost: float) -> None:
        """
        Update the cost of a material
        """
        material = self.db.query(Material).filter(Material.name == material_name).first()
        if material:
            material.cost = new_cost
            self.db.commit()
        else:
            material = Material(name=material_name, cost=new_cost)
            self.db.add(material)
            self.db.commit()