from fastapi import FastAPI, HTTPException, Query, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI(title="API Mata Kuliah - P11")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class MatkulIn(BaseModel):
    kode: str = Field(..., min_length=4, max_length=10, pattern=r"^[A-Z0-9-]+$")
    nama: str = Field(..., min_length=3, max_length=100)
    sks: int = Field(..., ge=1, le=6)

class MatkulOut(MatkulIn):
    pass

db_matkul: list[dict] = [
    {"kode": "IF25-22014", "nama": "Pengembangan Aplikasi Web", "sks": 3},
    {"kode": "IF25-40410", "nama": "Pengolahan Citra Digital", "sks": 3},
    {"kode": "IF25-40402", "nama": "Mahadata", "sks": 3},
]

@app.get("/")
def beranda():
    return {"pesan": "Server FastAPI P11 aktif", "nim": "123140016"}

@app.get("/halo/{nama}")
def sapa_pengguna(nama: str):
    return {"pesan": f"Halo, {nama}! Selamat datang di layanan API Mata Kuliah."}

@app.get("/matkul", response_model=list[MatkulOut])
def daftar_matkul(
    sks: Optional[int] = Query(None, ge=1, le=6),
    limit: int = Query(11, ge=1, le=50)
):
    hasil = db_matkul
    if sks is not None:
        hasil = [m for m in hasil if m["sks"] == sks]
    return hasil[:limit]

@app.get("/matkul/{kode}", response_model=MatkulOut)
def detail_matkul(kode: str):
    for m in db_matkul:
        if m["kode"].lower() == kode.lower():
            return m
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Mata kuliah dengan kode '{kode}' tidak ditemukan"
    )

@app.post("/matkul", response_model=MatkulOut, status_code=status.HTTP_201_CREATED)
def tambah_matkul(data: MatkulIn):
    for m in db_matkul:
        if m["kode"].lower() == data.kode.lower():
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"Kode mata kuliah '{data.kode}' sudah terdaftar"
            )
    matkul_baru = data.model_dump()
    db_matkul.append(matkul_baru)
    return matkul_baru

@app.put("/matkul/{kode}", response_model=MatkulOut)
def ubah_matkul(kode: str, data: MatkulIn):
    for idx, m in enumerate(db_matkul):
        if m["kode"].lower() == kode.lower():
            if data.kode.lower() != kode.lower():
                if any(item["kode"].lower() == data.kode.lower() for item in db_matkul):
                    raise HTTPException(
                        status_code=status.HTTP_409_CONFLICT,
                        detail=f"Kode '{data.kode}' sudah digunakan mata kuliah lain"
                    )
            matkul_terbarui = data.model_dump()
            db_matkul[idx] = matkul_terbarui
            return matkul_terbarui
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Mata kuliah dengan kode '{kode}' tidak ditemukan"
    )

@app.delete("/matkul/{kode}", status_code=status.HTTP_204_NO_CONTENT)
def hapus_matkul(kode: str):
    for idx, m in enumerate(db_matkul):
        if m["kode"].lower() == kode.lower():
            db_matkul.pop(idx)
            return
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Mata kuliah dengan kode '{kode}' tidak ditemukan"
    )