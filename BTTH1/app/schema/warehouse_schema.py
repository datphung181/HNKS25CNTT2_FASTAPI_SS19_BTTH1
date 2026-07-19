from pydantic import BaseModel, ConfigDict

class WarehouseCreate(BaseModel):
    warehouse_name: str
    location: str
    
class PackageInWarehouse(BaseModel):
    id: int
    package_code: str
    weight: float
    
    model_config = ConfigDict(from_attributes=True)
    
class WarehouseDetailResponse(BaseModel):
    id: int
    warehouse_name: str
    location: str
    packages: list[PackageInWarehouse]
    