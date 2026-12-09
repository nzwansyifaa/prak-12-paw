from sqlalchemy import select

from app.database import SessionLocal
from app.models import Matkul

KODE = "IF25-22021"


def main():
    with SessionLocal() as db:
        matkul = Matkul(
            kode=KODE,
            nama="Jaringan Komputer",
            sks=3,
            deskripsi="Sengaja tidak di-commit untuk percobaan Bagian 2 Nomor 4",
        )
        db.add(matkul)
        db.flush()
        print(f"Di dalam Session sebelum ditutup: {matkul.kode} {matkul.nama}")
        # db.commit() sengaja dihapus. Saat Session ditutup, transaksi
        # yang belum di-commit di-rollback oleh SQLAlchemy/PostgreSQL.

    with SessionLocal() as db:
        tersimpan = db.scalar(select(Matkul).where(Matkul.kode == KODE))
        print(f"Setelah Session dibuka lagi: {tersimpan}")


if __name__ == "__main__":
    main()
