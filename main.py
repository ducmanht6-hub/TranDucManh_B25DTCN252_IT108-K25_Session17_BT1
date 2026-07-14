from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import Base, engine, get_db
import model
import service

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Supply Chain API")


@app.get("/")
def home():
    return {"message": "Supply Chain API"}


@app.get("/warehouses")
def get_warehouses(db: Session = Depends(get_db)):
    return service.get_warehouses(db)


@app.get("/packages")
def get_packages(db: Session = Depends(get_db)):
    return service.get_packages(db)


@app.get("/waybills")
def get_waybills(db: Session = Depends(get_db)):
    return service.get_waybills(db)


@app.get("/trucks")
def get_trucks(db: Session = Depends(get_db)):
    return service.get_trucks(db)