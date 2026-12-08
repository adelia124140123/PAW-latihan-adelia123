import os                                   # membaca environment variable
from dotenv import load_dotenv              # pembaca berkas .env
from sqlalchemy import create_engine        # pembuat koneksi
from sqlalchemy.orm import sessionmaker, DeclarativeBase

load_dotenv()                               # muat isi .env
engine = create_engine(os.environ["DATABASE_URL"])  # mesin koneksi
SessionLocal = sessionmaker(bind=engine)    # pabrik sesi

class Base(DeclarativeBase):                # induk semua model
    pass                                    # tanpa isi tambahan