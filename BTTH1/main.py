from fastapi import FastAPI
from database import Base, engine
from app.router.warehouse_router import router as warehouse_router
from app.router.package_router import router as package_router
from app.router.waybill_router import router as waybill_router


app = FastAPI()

Base.metadata.create_all(bind=engine)


app.include_router(warehouse_router)
app.include_router(package_router)
app.include_router(waybill_router)