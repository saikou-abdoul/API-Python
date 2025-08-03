from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas
from database import engine, SessionLocal


models.Base.metadata.create_all(bind=engine)


app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/product/", response_model=schemas.ProductResponse)
def create_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    db_product = db.query(models.Product).filter(models.Product.designation == product.designation).first()
    if db_product:
        raise HTTPException(status_code=400, detail="produit dejà enregistré")
    new_product = models.Product(designation= product.designation, categorie = product.categorie, quantite = product.quantite)
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

@app.get("/product/", response_model=list[schemas.ProductResponse])
def get_users(db: Session = Depends(get_db)):
    return db.query(models.Product).all()



@app.get("/product/{product_id}", response_model=schemas.ProductResponse)
def get_user(product_id: int, db: Session = Depends(get_db)):
    product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Produit non trouvé")
    return product

