# Praktikum 12 PAW: Basis Data PostgreSQL

Hands-on Pertemuan 12 IF25-22014 Pengembangan Aplikasi Web, dikerjakan dari starter code `informatika-itera/IF25-22014-Pengembangan-Aplikasi-Web` dan website UTS `nzwansyifaa/uts-paw`.

- Nama: Nazwa Nasyifaa Mega
- NIM: 124140169
- Kelas: RA
- Nilai A: 9
- Nilai B: 6
- Tema UTS: Portofolio Proyek

## Isi

- `schema.sql` dan `seed.sql`: tabel dan data awal KRS.
- `query.sql`: query Bagian 1, termasuk INSERT data diri, JOIN tiga tabel, GROUP BY, dan HAVING.
- `app/database.py`: engine SQLAlchemy, `Base`, dan dependency `get_db`.
- `app/models.py`: model `Matkul`, `Kategori`, dan `Item`.
- `coba.py`: mencetak mata kuliah ber-SKS 3 dan menambahkan Sistem Operasi dengan `db.commit()`.
- `coba_tanpa_commit.py`: percobaan menghapus `db.commit()` untuk melihat rollback.
- `alembic/`: migrasi tabel `matkul`, kolom `deskripsi`, lalu tabel `kategori` dan `item`.
- `app/main.py`: API FastAPI CRUD `/matkul` dan CRUD `/item` dari PostgreSQL.
- `frontend/`: website UTS yang mengambil, menambah, dan menghapus item lewat `fetch` ke API.
- `docs/124140169_TUGAS3_PEMWEB.pdf`: dokumen Bagian 4 Nomor 4.

## Menyiapkan PostgreSQL

```bash
createdb krs_124140169
psql -d krs_124140169 -f schema.sql
psql -d krs_124140169 -f seed.sql
psql -d krs_124140169 -f query.sql
```

Salin `.env.example` menjadi `.env`, lalu sesuaikan password dan nama basis datanya. Berkas `.env` tidak boleh di-commit.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Karena tabel `matkul` sudah dibuat oleh `schema.sql`, tandai migrasi pertama sebagai sudah diterapkan, lalu jalankan migrasi berikutnya:

```bash
alembic stamp 0001_matkul
alembic upgrade head
psql -d krs_124140169 -f seed_uts.sql
```

Pada basis data kosong, cukup jalankan `alembic upgrade head` untuk membuat tabel `matkul`, `kategori`, dan `item`.

## Menjalankan API dan frontend

```bash
fastapi dev app/main.py
```

Dokumentasi interaktif tersedia di `http://localhost:8000/docs`.

Pada terminal lain:

```bash
cd frontend
npm install
npm run dev
```

Frontend membaca alamat API dari `VITE_API_URL` dan memakai `http://localhost:8000` sebagai nilai bawaan.

## Pengujian

```bash
pip install -r requirements-dev.txt
DATABASE_URL=postgresql+psycopg://postgres:password@localhost:5432/krs_test_124140169 python3 -m pytest -q
cd frontend && npm test && npm run build
```

Data API disimpan di PostgreSQL, jadi data yang sudah di-commit tetap ada setelah server FastAPI dimatikan dan dinyalakan lagi.
