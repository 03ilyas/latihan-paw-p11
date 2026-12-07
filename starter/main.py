from fastapi import FastAPI, HTTPException, Query, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI(title="API KRS")

# TODO tingkat 3: CORSMiddleware untuk http://localhost:3000
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class MatkulIn(BaseModel):
    kode: str = Field(..., min_length=4, max_length=15, pattern=r"^[A-Z0-9-]+$")
    nama: str = Field(..., min_length=3, max_length=100)
    sks: int = Field(..., ge=1, le=6)

class MatkulOut(MatkulIn):
    pass

DATA: list[dict] = [
    {"kode": "IF25-22014", "nama": "Pengembangan Aplikasi Web", "sks": 3},
    {"kode": "IF25-22017", "nama": "Pengembangan Aplikasi Mobile", "sks": 3},
    {"kode": "IF25-21012", "nama": "Basis Data", "sks": 3},
    {"kode": "IF25-21099", "nama": "Kerja Praktik", "sks": 2},
]

@app.get("/")
def beranda():
    return {"pesan": "API KRS berjalan"}

@app.get("/halo/{nama}")
def sapa(nama: str):
    return {"pesan": f"Halo, {nama}! Selamat datang di API KRS."}

# TODO 1: GET /matkul dengan query sks (opsional) dan batas (bawaan 5 + A)
@app.get("/matkul", response_model=list[MatkulOut])
def daftar_matkul(
    sks: Optional[int] = Query(None, ge=1, le=6),
    limit: int = Query(11, ge=1, le=50)
):
    hasil = DATA
    if sks is not None:
        hasil = [m for m in hasil if m["sks"] == sks]
    return hasil[:limit]

# TODO 2: GET /matkul/{kode}, 404 bila tidak ada
@app.get("/matkul/{kode}", response_model=MatkulOut)
def detail_matkul(kode: str):
    for m in DATA:
        if m["kode"].lower() == kode.lower():
            return m
    raise HTTPException(status_code=404, detail=f"Mata kuliah {kode} tidak ditemukan")

# TODO 3: model MatkulIn dan POST /matkul (201, 409 bila kode sudah ada)
@app.post("/matkul", response_model=MatkulOut, status_code=status.HTTP_201_CREATED)
def tambah_matkul(data: MatkulIn):
    for m in DATA:
        if m["kode"].lower() == data.kode.lower():
            raise HTTPException(status_code=409, detail=f"Kode mata kuliah {data.kode} sudah ada")
    item_baru = data.model_dump()
    DATA.append(item_baru)
    return item_baru

# TODO 4: PUT /matkul/{kode} dan DELETE /matkul/{kode} (204)
@app.put("/matkul/{kode}", response_model=MatkulOut)
def ubah_matkul(kode: str, data: MatkulIn):
    for i, m in enumerate(DATA):
        if m["kode"].lower() == kode.lower():
            if data.kode.lower() != kode.lower() and any(x["kode"].lower() == data.kode.lower() for x in DATA):
                raise HTTPException(status_code=409, detail=f"Kode {data.kode} sudah dipakai")
            item_update = data.model_dump()
            DATA[i] = item_update
            return item_update
    raise HTTPException(status_code=404, detail=f"Mata kuliah {kode} tidak ditemukan")