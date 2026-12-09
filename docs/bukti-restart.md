# Bukti Data Setelah Restart

Mata kuliah ditambahkan lewat endpoint yang sama dengan yang dipakai halaman `/docs`:

```text
POST /matkul
{"kode":"IF25-22022","nama":"Keamanan Siber","sks":3,"deskripsi":"Ditambahkan untuk bukti data setelah restart"}
HTTP 201
{"kode":"IF25-22022","nama":"Keamanan Siber","sks":3,"deskripsi":"Ditambahkan untuk bukti data setelah restart","id":8}
```

Server FastAPI kemudian dimatikan dan dinyalakan lagi. Data masih dapat diambil dari PostgreSQL:

```text
GET /matkul/IF25-22022
HTTP 200
{"kode":"IF25-22022","nama":"Keamanan Siber","sks":3,"deskripsi":"Ditambahkan untuk bukti data setelah restart","id":8}
```

Item portofolio `Praktikum 12 PAW` juga masih ada setelah restart, dengan total 11 item pada `GET /item`.
