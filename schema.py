from pydantic import BaseModel


class WarehouseSchema(BaseModel):
    warehouse_name: str
    location: str

    class Config:
        from_attributes = True


class PackageSchema(BaseModel):
    package_code: str
    weight: float
    warehouse_id: int

    class Config:
        from_attributes = True


class WaybillSchema(BaseModel):
    tracking_number: str
    shipping_status: str

    class Config:
        from_attributes = True


class TruckSchema(BaseModel):
    license_plate: str

    class Config:
        from_attributes = True