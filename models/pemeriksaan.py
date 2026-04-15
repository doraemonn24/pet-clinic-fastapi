from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey
from sqlalchemy.orm import relationship
from database import Base
import datetime

class Pemeriksaan(Base):
    __tablename__ = "pemeriksaan"

    id = Column(Integer, primary_key=True, index=True)
    tanggal = Column(Date, default=datetime.date.today)
    keluhan = Column(String, nullable=False)
    diagnosis = Column(String)
    obat = Column(String)
    biaya = Column(Float, default=0)
    hewan_id = Column(Integer, ForeignKey("hewan.id"))

    # Relasi
    hewan = relationship("Hewan", back_populates="pemeriksaan")