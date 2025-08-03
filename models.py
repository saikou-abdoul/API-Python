from sqlalchemy import Column, Integer, String
from database import Base


class Product(Base):
    __tablename__ = "products"


    id = Column(Integer, primary_key=True, index=True)
    designation = Column(String(25), index=True)
    categorie = Column(String(50), index=True)
    quantite = Column(Integer, index=True )
