from fastapi import FastAPI, HTTPException, Query, status
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional

app = FastAPI(title="API Mata Kuliah - P11")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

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

@app.get("/matkul")
def daftar_matkul(
    sks: Optional[int] = Query(None, ge=1, le=6),
    limit: int = Query(11, ge=1, le=50)
):
    hasil = db_matkul
    if sks is not None:
        hasil = [m for m in hasil if m["sks"] == sks]
    return hasil[:limit]

@app.get("/matkul/{kode}")
def detail_matkul(kode: str):
    for m in db_matkul:
        if m["kode"].lower() == kode.lower():
            return m
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Mata kuliah dengan kode '{kode}' tidak ditemukan"
    )