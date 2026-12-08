from sqlalchemy import String, CheckConstraint       # tipe teks dan aturan
from sqlalchemy.orm import Mapped, mapped_column     # pendefinisi kolom
from database import Base                            # induk model

class Matkul(Base):                                  # class mewakili tabel
    __tablename__ = "matkul"                         # nama tabel
    __table_args__ = (CheckConstraint("sks BETWEEN 1 AND 6"),)  # batas SKS

    id: Mapped[int] = mapped_column(primary_key=True)           # kunci utama
    kode: Mapped[str] = mapped_column(String(12), unique=True)  # harus unik
    nama: Mapped[str]                                # wajib diisi
    sks: Mapped[int]                                 # wajib diisi
    deskripsi: Mapped[str | None]            # teks, boleh kosong