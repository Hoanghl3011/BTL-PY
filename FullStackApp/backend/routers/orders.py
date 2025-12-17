# app/routers/orders.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from decimal import Decimal
from ..database import get_db
from ..schemas import schemas
from ..models import models
from ..deps import get_current_user

router = APIRouter(prefix="/orders", tags=["orders"])

@router.post("/", response_model=schemas.OrderOut)
def create_order(payload: schemas.OrderCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    # tính tổng tiền
    total = Decimal("0.00")
    items_data = []
    for it in payload.items:
        product = db.query(models.SanPham).filter(models.SanPham.MaSP == it.MaSP).first()
        if not product:
            raise HTTPException(status_code=404, detail=f"Product {it.MaSP} not found")
        price = Decimal(str(product.GiaBan))
        line_total = price * it.SoLuong
        total += line_total
        items_data.append((it.MaSP, it.SoLuong, price))

    tong = total
    giam = Decimal(str(payload.GiamGia or 0))
    thanh = (tong - giam) if tong - giam >= 0 else Decimal("0.00")

    order = models.DonHang(
        MaTK=user.MaTK,
        TongTien=tong,
        GiamGia=giam,
        ThanhTien=thanh,
        TrangThaiDH="pending"
    )
    db.add(order)
    db.flush()  # get MaDH
    # insert order items
    for (masp, qty, price) in items_data:
        item = models.ChiTietDonHang(MaSP=masp, MaDH=order.MaDH, SoLuong=qty, DonGia=price)
        db.add(item)
    db.commit()
    db.refresh(order)
    return order

@router.get("/", response_model=list[schemas.OrderOut])
def list_orders(db: Session = Depends(get_db), user=Depends(get_current_user)):
    orders = db.query(models.DonHang).filter(models.DonHang.MaTK == user.MaTK).all()
    return orders
