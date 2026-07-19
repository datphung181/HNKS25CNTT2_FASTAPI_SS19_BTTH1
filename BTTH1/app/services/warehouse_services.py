from app.schema.warehouse_schema import WarehouseCreate, WarehouseDetailResponse
from sqlalchemy.orm import Session, joinedload
from app.models.warehouse_model import WarehouseModel
from app.models.package_model import PackageModel
from app.models.waybill_model import WaybillModel


def create_warehouse_service(new_warehouse: WarehouseCreate, db: Session):
    try:
        new = WarehouseModel(**new_warehouse.model_dump())

        db.add(new)
        db.commit()
        db.refresh(new)
        
        return new
    except:
        db.rollback()
        
    
def get_warehouse_by_id_service(id: int, db: Session):
    warehouse = db.query(WarehouseModel).options(
        joinedload(WarehouseModel.packages)
    ).filter(WarehouseModel.id == id).first()
    if not warehouse:
        return 'Not found'
    
    list_packages = []
    for package in warehouse.packages:
        list_packages.append(package)
    
    
    return WarehouseDetailResponse(
        id = warehouse.id,
        warehouse_name = warehouse.warehouse_name,
        location = warehouse.location,
        packages = list_packages
    )