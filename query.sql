-- Praktikum 12 PAW: Basis Data PostgreSQL
-- Nazwa Nasyifaa Mega, NIM 124140169, kelas RA
-- A = 9, B = 6

-- Bagian 1 Nomor 1
-- Jalankan dari terminal:
--   createdb krs_124140169
--   psql -d krs_124140169 -f schema.sql
--   psql -d krs_124140169 -f seed.sql
-- Query berikut memeriksa tabel dan data awal yang terbentuk.
SELECT table_name
FROM information_schema.tables
WHERE table_schema = 'public'
ORDER BY table_name;

SELECT * FROM mahasiswa ORDER BY id;
SELECT * FROM matkul ORDER BY kode;
SELECT * FROM krs ORDER BY mahasiswa_id, matkul_id;
