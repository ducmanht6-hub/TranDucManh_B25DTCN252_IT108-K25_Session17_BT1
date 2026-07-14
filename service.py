from sqlalchemy.orm import Session

from model import Warehouse, Package, Waybill, Truck


def get_warehouses(db: Session):
    return db.query(Warehouse).all()


def get_packages(db: Session):
    return db.query(Package).all()


def get_waybills(db: Session):
    return db.query(Waybill).all()


def get_trucks(db: Session):
    return db.query(Truck).all()