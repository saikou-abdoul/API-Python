from pydantic import BaseModel

class ProductCreate(BaseModel):
    designation: str
    categorie: str
    quantite: int


class ProductResponse(ProductCreate):
    id: int


    class Config:
        orm_mode = True
