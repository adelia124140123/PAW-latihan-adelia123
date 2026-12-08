from sqlalchemy import select               # pembuat query
from database import SessionLocal           # pabrik sesi
from models import Matkul                   # model matkul

with SessionLocal() as db:                  # buka sesi
    db.add(Matkul(kode="IF25-30002", nama="Keamanan Siber", sks=3))  # tanpa commit

    query = select(Matkul).where(Matkul.sks == 3).order_by(Matkul.nama)  # SKS 3
    for mk in db.scalars(query):            # ambil hasil
        print(mk.kode, mk.nama, mk.sks)     # cetak