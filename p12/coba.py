from sqlalchemy import select               # pembuat query SELECT
from database import SessionLocal           # pabrik sesi
from models import Matkul                   # model tabel matkul

with SessionLocal() as db:                  # buka sesi, tutup otomatis
    query = select(Matkul).where(Matkul.sks == 3).order_by(Matkul.nama)  # SKS 3, urut nama
    for mk in db.scalars(query):            # ambil satu per satu
        print(mk.kode, mk.nama, mk.sks)     # cetak