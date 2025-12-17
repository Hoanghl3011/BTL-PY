# app/schemas.py
from pydantic import BaseModel, EmailStr, condecimal
from typing import Optional, List
from datetime import datetime

# Auth
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str
    maPQ: int = 2

class UserOut(BaseModel):
    MaTK: int
    TenDangNhap: str
    Email: EmailStr
    class Config:
        orm_mode = True

# Product - San Pham
class ProductBase(BaseModel):
    TenSP: str
    GiaBan: condecimal(max_digits=12, decimal_places=2)
    MoTa: Optional[str] = None
    MaDM: Optional[int] = None
    ThongSo: Optional[str] = None

class ProductCreate(ProductBase):
    pass

class ProductOut(ProductBase):
    MaSP: int
    NgayTao: Optional[datetime] = None
    class Config:
        orm_mode = True

# Order- Don Hang
class OrderItemCreate(BaseModel):
    MaSP: int
    SoLuong: int

class OrderCreate(BaseModel):
    MaTK: int
    items: List[OrderItemCreate]
    GiamGia: Optional[condecimal(max_digits=12, decimal_places=2)] = 0

class OrderOut(BaseModel):
    MaDH: int
    MaTK: int
    NgayDat: datetime
    ThanhTien: condecimal(max_digits=14, decimal_places=2)
    TongTien: condecimal(max_digits=14, decimal_places=2)
    TrangThaiDH: str
    class Config:
        orm_mode = True

# Stats
class RevenueByDay(BaseModel):
    date: datetime
    revenue: condecimal(max_digits=14, decimal_places=2)
