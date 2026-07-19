from database import Base
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

class WarehouseModel(Base):
    __tablename__ = 'warehouses'
    id = Column(Integer, primary_key=True)
    warehouse_name = Column(String(50), nullable=False)
    location = Column(String(50), nullable=False)
    
    packages = relationship(
        "PackageModel",
        back_populates='warehouse'
    )
    