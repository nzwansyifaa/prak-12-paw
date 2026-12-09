# Diagram Tabel Portofolio Proyek

```text
+-------------------+        +----------------------+
| kategori          |        | item                 |
+-------------------+        +----------------------+
| id (PK)           |<-------| kategori_id (FK)     |
| nama (UNIQUE)     |   1:N  | id (PK)              |
+-------------------+        | judul                |
                             | teknologi            |
                             | tahun                |
                             | tautan               |
                             +----------------------+
```

## Tabel `kategori`

| Kolom | Tipe | Constraint |
|---|---|---|
| `id` | `INTEGER` | `PRIMARY KEY` |
| `nama` | `VARCHAR(50)` | `UNIQUE NOT NULL`, `CHECK (length(nama) >= 3)` |

## Tabel `item`

| Kolom | Tipe | Constraint |
|---|---|---|
| `id` | `INTEGER` | `PRIMARY KEY` |
| `judul` | `VARCHAR(150)` | `NOT NULL`, `CHECK (length(judul) >= 3)` |
| `kategori_id` | `INTEGER` | `NOT NULL`, `REFERENCES kategori(id) ON DELETE RESTRICT` |
| `teknologi` | `VARCHAR(100)` | `NOT NULL` |
| `tahun` | `INTEGER` | `NOT NULL`, `CHECK (tahun BETWEEN 1900 AND 2100)` |
| `tautan` | `TEXT` | `NOT NULL` |

Satu kategori dapat memiliki banyak item, sedangkan setiap item wajib memiliki satu kategori.
