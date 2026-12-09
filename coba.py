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


if __name__ == "__main__":
    main()
