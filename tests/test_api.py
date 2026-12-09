from fastapi.testclient import TestClient
from sqlalchemy import delete

from app.database import Base, SessionLocal, engine
from app.main import app
from app.models import Item, Kategori, Matkul

client = TestClient(app)


def setup_module():
    Base.metadata.create_all(bind=engine)


def setup_function():
    with SessionLocal() as db:
        db.execute(delete(Item))
        db.execute(delete(Kategori))
        db.execute(delete(Matkul))
        db.add_all(
            [
                Matkul(kode="IF25-22014", nama="Pengembangan Aplikasi Web", sks=3),
                Matkul(kode="IF25-21012", nama="Basis Data", sks=3),
            ]
        )
        db.commit()


def test_matkul_crud_dan_duplikat():
    respons = client.get("/matkul")
    assert respons.status_code == 200
    assert [item["kode"] for item in respons.json()] == ["IF25-21012", "IF25-22014"]

    data = {
        "kode": "IF25-22020",
        "nama": "Sistem Operasi",
        "sks": 3,
        "deskripsi": "Proses dan memori",
    }
    assert client.post("/matkul", json=data).status_code == 201
    assert client.post("/matkul", json=data).status_code == 409

    data["sks"] = 2
    respons = client.put("/matkul/IF25-22020", json=data)
    assert respons.status_code == 200
    assert respons.json()["sks"] == 2

    assert client.delete("/matkul/IF25-22020").status_code == 204
    assert client.get("/matkul/IF25-22020").status_code == 404
    assert client.delete("/matkul/IF25-22020").status_code == 404


def test_item_crud_dengan_kategori():
    data = {
        "judul": "Praktikum 12 PAW",
        "kategori": "Web",
        "teknologi": "React, FastAPI, PostgreSQL",
        "tahun": 2026,
        "tautan": "https://github.com/nzwansyifaa/prak-12-paw",
    }
    respons = client.post("/item", json=data)
    assert respons.status_code == 201
    item = respons.json()
    assert item["kategori"] == "Web"

    assert client.get("/kategori").json() == [{"id": item["id"], "nama": "Web"}] or len(
        client.get("/kategori").json()
    ) == 1
    assert client.get(f"/item/{item['id']}").json()["judul"] == "Praktikum 12 PAW"

    data["judul"] = "Praktikum 12 PAW PostgreSQL"
    respons = client.put(f"/item/{item['id']}", json=data)
    assert respons.status_code == 200
    assert respons.json()["judul"].endswith("PostgreSQL")

    assert client.delete(f"/item/{item['id']}").status_code == 204
    assert client.get(f"/item/{item['id']}").status_code == 404
