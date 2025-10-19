from typing import List, Dict
from sqlalchemy.orm import Session
from schemas.database import Competitor

class CompetitorsRepository:
    def __init__(self, db: Session):
        self.db = db
    
    async def get_pricing(self, materials: List[str]) -> Dict[str, Dict[str, float]]:
        """
        Get competitor pricing for materials
        """
        competitors = self.db.query(Competitor).filter(
            Competitor.material_name.in_(materials)
        ).all()
        
        result = {}
        for competitor in competitors:
            if competitor.company_name not in result:
                result[competitor.company_name] = {"final_price": 0.0}
            result[competitor.company_name]["final_price"] += competitor.price
        
        return result
    
    async def update_pricing(
        self,
        company_name: str,
        material_name: str,
        price: float
    ) -> None:
        """
        Update competitor pricing
        """
        competitor = self.db.query(Competitor).filter(
            Competitor.company_name == company_name,
            Competitor.material_name == material_name
        ).first()
        
        if competitor:
            competitor.price = price
            self.db.commit()
        else:
            competitor = Competitor(
                company_name=company_name,
                material_name=material_name,
                price=price
            )
            self.db.add(competitor)
            self.db.commit()