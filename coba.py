from sqlalchemy import select

from app.database import SessionLocal
from app.models import Matkul


def main():
    with SessionLocal() as db:
        print("Mata kuliah ber-SKS 3 urut nama:")
        daftar = db.scalars(
            select(Matkul).where(Matkul.sks == 3).order_by(Matkul.nama)
        ).all()
        for matkul in daftar:
            print(f"- {matkul.kode} {matkul.nama} ({matkul.sks} SKS)")

        kode = "IF25-22020"
        matkul = db.scalar(select(Matkul).where(Matkul.kode == kode))
        if matkul is None:
            matkul = Matkul(
                kode=kode,
                nama="Sistem Operasi",
                sks=3,
                deskripsi="Ditambahkan lewat coba.py",
            )
            db.add(matkul)
            db.commit()
            db.refresh(matkul)
            print(f"Ditambahkan: {matkul.kode} {matkul.nama}")
        else:
            print(f"Sudah ada di basis data: {matkul.kode} {matkul.nama}")


if __name__ == "__main__":
    main()
