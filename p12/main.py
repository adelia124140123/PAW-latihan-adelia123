from fastapi import FastAPI, Depends, HTTPException, Query  # alat API
from fastapi.middleware.cors import CORSMiddleware          # CORS
from pydantic import BaseModel, Field                       # validasi
from sqlalchemy import select                               # query SELECT
from sqlalchemy.exc import IntegrityError                   # error database
from sqlalchemy.orm import Session                          # tipe sesi
from database import SessionLocal                           # pabrik sesi
from models import Matkul                                   # model tabel

app = FastAPI(title="API KRS")                              # aplikasi
app.add_middleware(                                         # pasang CORS
    CORSMiddleware,                                         # jenisnya
    allow_origins=["http://localhost:3000"],                # Next.js
    allow_methods=["*"],                                    # semua method
    allow_headers=["*"],                                    # semua header
)

class MatkulIn(BaseModel):                                  # data masuk
    kode: str = Field(pattern=r"^IF\d{2}-\d{5}$")           # format IF25-22014
    nama: str = Field(min_length=3)                         # minimal 3 huruf
    sks: int = Field(ge=1, le=6)                            # 1 sampai 6
    deskripsi: str | None = None                            # opsional

class MatkulOut(MatkulIn):                                  # data keluar
    id: int                                                 # plus id

def get_db():                                               # penyedia sesi
    with SessionLocal() as db:                              # buka sesi
        yield db                                            # pinjamkan

def cari(db: Session, kode: str) -> Matkul:                 # pencari matkul
    mk = db.scalar(select(Matkul).where(Matkul.kode == kode))  # cari kode
    if mk is None:                                          # tidak ketemu
        raise HTTPException(404, "Mata kuliah tidak ditemukan")  # 404
    return mk                                               # kembalikan

def simpan(db: Session):                                    # commit aman
    try:                                                    # coba
        db.commit()                                         # simpan permanen
    except IntegrityError:                                  # kode kembar
        db.rollback()                                       # batalkan
        raise HTTPException(409, "Kode sudah ada")          # 409

@app.get("/")                                               # beranda
def beranda():
    return {"pesan": "API KRS berjalan"}                    # tanda hidup

@app.get("/matkul", response_model=list[MatkulOut])         # daftar
def daftar_matkul(sks: int | None = None, batas: int = Query(8, ge=0),
                  db: Session = Depends(get_db)):           # filter dan batas
    q = select(Matkul).order_by(Matkul.id)                  # urut id
    if sks is not None:                                     # jika difilter
        q = q.where(Matkul.sks == sks)                      # saring SKS
    return db.scalars(q.limit(batas)).all()                 # ambil hasil

@app.get("/matkul/{kode}", response_model=MatkulOut)        # detail
def detail_matkul(kode: str, db: Session = Depends(get_db)):
    return cari(db, kode)                                   # cari atau 404

@app.get("/halo/{nama}")                                    # sapaan
def halo(nama: str):
    return {"pesan": f"Halo, {nama}!"}                      # balas nama

@app.post("/matkul", response_model=MatkulOut, status_code=201)  # tambah
def tambah(m: MatkulIn, db: Session = Depends(get_db)):
    mk = Matkul(**m.model_dump())                           # jadi objek
    db.add(mk)                                              # siapkan
    simpan(db)                                              # commit
    return mk                                               # kirim hasil

@app.put("/matkul/{kode}", response_model=MatkulOut)        # ubah
def ubah(kode: str, m: MatkulIn, db: Session = Depends(get_db)):
    mk = cari(db, kode)                                     # cari dulu
    for k, v in m.model_dump(exclude_unset=True).items():   # field terkirim
        setattr(mk, k, v)                                   # ganti nilai
    simpan(db)                                              # commit
    return mk                                               # kirim hasil

@app.delete("/matkul/{kode}", status_code=204)              # hapus
def hapus(kode: str, db: Session = Depends(get_db)):
    db.delete(cari(db, kode))                               # tandai hapus
    simpan(db)                                              # commit