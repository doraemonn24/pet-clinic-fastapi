from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Hewan(Base):
    __tablename__ = "hewan"

    id = Column(Integer, primary_key=True, index=True)
    nama = Column(String, nullable=False)
    jenis = Column(String, nullable=False)  # kucing, anjing, dll
    ras = Column(String)
    umur = Column(Integer)
    user_id = Column(Integer, ForeignKey("users.id"))

    # Relasi
    pemilik = relationship("User", back_populates="hewan")
    pemeriksaan = relationship("Pemeriksaan", back_populates="hewan")