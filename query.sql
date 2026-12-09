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

-- Bagian 1 Nomor 2
-- A = 9, jadi jumlah mata kuliah yang diambil adalah 3 + (9 mod 3) = 3.
INSERT INTO mahasiswa (nim, nama)
VALUES ('124140169', 'Nazwa Nasyifaa Mega')
ON CONFLICT (nim) DO UPDATE SET nama = EXCLUDED.nama;

INSERT INTO krs (mahasiswa_id, matkul_id, semester)
SELECT m.id, mk.id, 3
FROM mahasiswa AS m
JOIN matkul AS mk
  ON mk.kode IN ('IF25-22014', 'IF25-22017', 'IF25-21012')
WHERE m.nim = '124140169'
ON CONFLICT (mahasiswa_id, matkul_id, semester) DO NOTHING;

-- Pemeriksaan tambahan dari hands-on: mata kuliah ber-SKS 3 urut nama,
-- lalu UPDATE satu mata kuliah dan SELECT lagi untuk melihat perubahannya.
SELECT kode, nama, sks
FROM matkul
WHERE sks = 3
ORDER BY nama;

SELECT kode, nama, sks
FROM matkul
WHERE kode = 'IF25-21099';

UPDATE matkul
SET sks = 3
WHERE kode = 'IF25-21099';

SELECT kode, nama, sks
FROM matkul
WHERE kode = 'IF25-21099';

-- Bagian 1 Nomor 3
-- KRS lengkap semester 3 dengan JOIN tiga tabel.
SELECT
    m.nim,
    m.nama AS nama_mahasiswa,
    mk.kode,
    mk.nama AS nama_matkul,
    mk.sks,
    k.semester
FROM krs AS k
JOIN mahasiswa AS m ON m.id = k.mahasiswa_id
JOIN matkul AS mk ON mk.id = k.matkul_id
WHERE k.semester = 3
ORDER BY m.nama, mk.nama;

-- Bagian 1 Nomor 4
-- Total SKS per mahasiswa yang di atas 6, dengan GROUP BY dan HAVING.
SELECT
    m.nim,
    m.nama AS nama_mahasiswa,
    SUM(mk.sks) AS total_sks
FROM mahasiswa AS m
JOIN krs AS k ON k.mahasiswa_id = m.id
JOIN matkul AS mk ON mk.id = k.matkul_id
GROUP BY m.id, m.nim, m.nama
HAVING SUM(mk.sks) > 6
ORDER BY total_sks DESC, m.nama;
