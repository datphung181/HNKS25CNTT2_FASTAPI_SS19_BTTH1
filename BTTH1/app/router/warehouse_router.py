from fastapi import APIRouter, Depends, HTTPException, status
from app.services.warehouse_services import create_warehouse_service, get_warehouse_by_id_service
from app.schema.warehouse_schema import WarehouseCreate
from sqlalchemy.orm import Session
from database import get_db


router = APIRouter(prefix='/warehouse', tags=['Warehouses'])

@router.post('/', status_code=status.HTTP_201_CREATED)
def create_warehouse(new: WarehouseCreate, db: Session = Depends(get_db)):
    warehouse = create_warehouse_service(new, db)
    
    return warehouse

@router.get('/{warehouse_id}')
def get_warehouse_by_id(warehouse_id: int, db: Session = Depends(get_db)):
    warehouse = get_warehouse_by_id_service(warehouse_id, db)
    
    if warehouse == 'Not found':
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='ID not found'
        )
    
    return warehouse

