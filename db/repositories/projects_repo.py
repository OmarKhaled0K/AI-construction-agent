from typing import List, Dict
from schemas.database import Project

class ProjectsRepository:
    def __init__(self, db: Session):
        self.db = db
    
    async def get_project(self, project_id: int) -> Dict:
        """
        Get project details
        """
        project = self.db.query(Project).filter(Project.id == project_id).first()
        if project:
            return {
                "id": project.id,
                "name": project.name,
                "materials": project.materials,
                "quantities": project.quantities
            }
        return None
    
    async def create_project(
        self,
        name: str,
        materials: List[str],
        quantities: List[float]
    ) -> Dict:
        """
        Create a new project
        """
        project = Project(
            name=name,
            materials=materials,
            quantities=quantities
        )
        self.db.add(project)
        self.db.commit()
        self.db.refresh(project)
        
        return {
            "id": project.id,
            "name": project.name,
            "materials": project.materials,
            "quantities": project.quantities
        }