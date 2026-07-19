from app.services.package_services import updata_package_service
from fastapi import APIRouter, Depends, HTTPException, status
from app.schema.package_schema import PackageUpdate
from sqlalchemy.orm import Session
from database import get_db


router = APIRouter(prefix='/packages', tags=['Packages'])

@router.patch('/{package_id}')
def update_package(package_id: int, upd_package: PackageUpdate, db: Session = Depends(get_db)):
    package = updata_package_service(package_id, upd_package, db)
    
    if package == 'Package not found':
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Package not found'
        )
    elif package == 'Warehouse not found':
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Warehouse not found'
        )
        
    return package

