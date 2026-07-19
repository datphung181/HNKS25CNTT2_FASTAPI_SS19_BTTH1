from app.services.waybill_services import delete_waybill_service
from fastapi import APIRouter, Depends, HTTPException, status
from app.schema.package_schema import PackageUpdate
from sqlalchemy.orm import Session
from database import get_db

router = APIRouter(prefix='/waybills', tags=['Waybills'])


@router.delete('/{package_id}')
def delete_waybill(waybill_id: int,  db: Session = Depends(get_db)):
    waybill = delete_waybill_service(waybill_id, db)
    
    if waybill == 'Waybill not found':
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Waybill not found'
        )
        
    return waybill