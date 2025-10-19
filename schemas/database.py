from sqlalchemy import Column, Integer, String, Float, JSON
from db.postgres import Base

class Material(Base):
    __tablename__ = "materials"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    cost = Column(Float)

class Competitor(Base):
    __tablename__ = "competitors"

    id = Column(Integer, primary_key=True, index=True)
    company_name = Column(String, index=True)
    material_name = Column(String, index=True)
    price = Column(Float)

class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    materials = Column(JSON)  # List of material names
    quantities = Column(JSON)  # List of quantities