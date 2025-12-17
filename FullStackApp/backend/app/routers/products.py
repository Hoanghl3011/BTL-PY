# app/routers/products.py
import os
from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from ..schemas import schemas
from ..models import models
from ..deps import get_current_user

router = APIRouter(prefix="/products", tags=["products"])

UPLOAD_DIR = os.path.join(os.path.dirname(__file__), "..", "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/", response_model=schemas.ProductOut)
def create_product(payload: schemas.ProductCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    # basic auth: allow only admin (MaPQ == 1). For demo, all users can create.
    p = models.SanPham(
        TenSP=payload.TenSP,
        GiaBan=payload.GiaBan,
        MoTa=payload.MoTa,
        MaDM=payload.MaDM,
        ThongSo=payload.ThongSo
    )
    db.add(p)
    db.commit()
    db.refresh(p)
    return p

@router.get("/", response_model=List[schemas.ProductOut])
def list_products(skip: int = 0, limit: int = 50, db: Session = Depends(get_db)):
    products = db.query(models.SanPham).offset(skip).limit(limit).all()
    return products

@router.get("/{product_id}", response_model=schemas.ProductOut)
def get_product(product_id: int, db: Session = Depends(get_db)):
    p = db.query(models.SanPham).filter(models.SanPham.MaSP == product_id).first()
    if not p:
        raise HTTPException(status_code=404, detail="Product not found")
    return p

@router.put("/{product_id}", response_model=schemas.ProductOut)
def update_product(product_id: int, payload: schemas.ProductCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    p = db.query(models.SanPham).filter(models.SanPham.MaSP == product_id).first()
    if not p:
        raise HTTPException(status_code=404, detail="Product not found")
    p.TenSP = payload.TenSP
    p.GiaBan = payload.GiaBan
    p.MoTa = payload.MoTa
    p.MaDM = payload.MaDM
    p.ThongSo = payload.ThongSo
    db.commit()
    db.refresh(p)
    return p

@router.delete("/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    p = db.query(models.SanPham).filter(models.SanPham.MaSP == product_id).first()
    if not p:
        raise HTTPException(status_code=404, detail="Product not found")
    db.delete(p)
    db.commit()
    return {"detail": "deleted"}

# Upload image for product
@router.post("/{product_id}/upload", response_model=dict)
async def upload_image(product_id: int, file: UploadFile = File(...), db: Session = Depends(get_db), user=Depends(get_current_user)):
    p = db.query(models.SanPham).filter(models.SanPham.MaSP == product_id).first()
    if not p:
        raise HTTPException(status_code=404, detail="Product not found")

    filename = f"{product_id}_{int(os.times()[4]*1000)}_{file.filename}"
    filepath = os.path.join(UPLOAD_DIR, filename)

    # save file
    with open(filepath, "wb") as f:
        content = await file.read()
        f.write(content)

    media = models.HinhAnhVideo(MaSP=product_id, Loai="image", DuongDanFile=filepath)
    db.add(media)
    db.commit()
    db.refresh(media)
    return {"filename": filename, "path": filepath}
