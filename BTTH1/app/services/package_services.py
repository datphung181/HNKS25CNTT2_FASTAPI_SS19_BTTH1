from sqlalchemy.orm import Session
from app.models.warehouse_model import WarehouseModel
from app.models.package_model import PackageModel
from app.models.waybill_model import WaybillModel
from app.schema.package_schema import PackageUpdate

def updata_package_service(id: int, upd_package: PackageUpdate, db: Session):
    try:
        package = db.query(PackageModel).filter(PackageModel.id == id).first()
        
        if not package:
            return 'Package not found'

        update_data = upd_package.model_dump(exclude_unset=True)
        
        if not update_data:
            return package
        
        if 'warehouse_id' in update_data:
            existed_warehouse = db.query(WarehouseModel).filter(WarehouseModel.id == update_data.warehouse_id).first()
            if not existed_warehouse:
                return 'Warehouse not found'
        
        for key, value in update_data.items():
            setattr(package, key, value)
            
        db.commit()
        db.refresh(package)
        
        return package
        
    except:
        db.rollback()