from pydantic import BaseModel, Field


class MatkulIn(BaseModel):
    kode: str = Field(pattern=r"^IF\d{2}-\d{5}$", examples=["IF25-22014"])
    nama: str = Field(min_length=3, examples=["Pengembangan Aplikasi Web"])
    sks: int = Field(ge=1, le=6, examples=[3])
    deskripsi: str | None = Field(default=None, examples=["FastAPI dan PostgreSQL"])


class MatkulOut(MatkulIn):
    id: int
