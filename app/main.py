from fastapi import Depends, FastAPI, HTTPException, Response, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Matkul
from app.schemas import MatkulIn, MatkulOut

app = FastAPI(title="API KRS dengan PostgreSQL")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def beranda():
    return {"pesan": "API KRS dengan PostgreSQL berjalan"}


def cari_matkul(db: Session, kode: str) -> Matkul | None:
    return db.scalar(select(Matkul).where(Matkul.kode == kode))


@app.get("/matkul", response_model=list[MatkulOut], tags=["Mata kuliah"])
def daftar_matkul(db: Session = Depends(get_db)):
    return db.scalars(select(Matkul).order_by(Matkul.nama)).all()


@app.get("/matkul/{kode}", response_model=MatkulOut, tags=["Mata kuliah"])
def detail_matkul(kode: str, db: Session = Depends(get_db)):
    matkul = cari_matkul(db, kode)
    if matkul is None:
        raise HTTPException(status_code=404, detail=f"Mata kuliah {kode} tidak ditemukan")
    return matkul


@app.post(
    "/matkul",
    response_model=MatkulOut,
    status_code=status.HTTP_201_CREATED,
    tags=["Mata kuliah"],
)
def tambah_matkul(data: MatkulIn, db: Session = Depends(get_db)):
    if cari_matkul(db, data.kode) is not None:
        raise HTTPException(status_code=409, detail=f"Kode {data.kode} sudah ada")
    matkul = Matkul(**data.model_dump())
    db.add(matkul)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail=f"Kode {data.kode} sudah ada") from None
    db.refresh(matkul)
    return matkul


@app.put("/matkul/{kode}", response_model=MatkulOut, tags=["Mata kuliah"])
def ubah_matkul(kode: str, data: MatkulIn, db: Session = Depends(get_db)):
    matkul = cari_matkul(db, kode)
    if matkul is None:
        raise HTTPException(status_code=404, detail=f"Mata kuliah {kode} tidak ditemukan")
    pemilik_kode = cari_matkul(db, data.kode)
    if pemilik_kode is not None and pemilik_kode.id != matkul.id:
        raise HTTPException(status_code=409, detail=f"Kode {data.kode} sudah ada")
    for field, nilai in data.model_dump().items():
        setattr(matkul, field, nilai)
    db.commit()
    db.refresh(matkul)
    return matkul


@app.delete(
    "/matkul/{kode}",
    status_code=status.HTTP_204_NO_CONTENT,
    tags=["Mata kuliah"],
)
def hapus_matkul(kode: str, db: Session = Depends(get_db)):
    matkul = cari_matkul(db, kode)
    if matkul is None:
        raise HTTPException(status_code=404, detail=f"Mata kuliah {kode} tidak ditemukan")
    db.delete(matkul)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
