from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List
from datetime import date


class DanhMuc(SQLModel, table=True):
    __tablename__ = "DanhMuc"

    MaDM: Optional[int] = Field(default=None, primary_key=True)
    TenDM: str = Field(max_length=255)
    Loai: Optional[str] = Field(default=None, max_length=100)
    MoTa: Optional[str] = Field(default=None)
    TrangThai: Optional[str] = Field(default=None, max_length=50)

    san_pham: List["SanPham"] = Relationship(back_populates="danh_muc")


class SanPham(SQLModel, table=True):
    __tablename__ = "SanPham"

    MaSP: Optional[int] = Field(default=None, primary_key=True)
    TenSP: str = Field(max_length=255)
    GiaBan: float
    NgayTao: Optional[date] = None
    MoTa: Optional[str] = None
    MaDM: Optional[int] = Field(default=None, foreign_key="DanhMuc.MaDM")
    ThongSo: Optional[str] = None
    
    danh_muc: Optional[DanhMuc] = Relationship(back_populates="san_pham")
