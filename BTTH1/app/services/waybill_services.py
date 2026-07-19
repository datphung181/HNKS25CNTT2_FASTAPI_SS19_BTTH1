from sqlalchemy.orm import Session
from app.models.warehouse_model import WarehouseModel
from app.models.package_model import PackageModel
from app.models.waybill_model import WaybillModel

def delete_waybill_service(id: int, db: Session):
    try:
        waybill = db.query(WaybillModel).filter(WaybillModel.id == id).first()
        
        if not waybill:
            return 'Waybill not found'
        
        db.delete(waybill)
        db.commit()
        
        return waybill

    except:
        db.rollback()