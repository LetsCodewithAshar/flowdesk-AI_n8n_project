from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..models import Product as ProductDB
from ..schemas import Product
from ..dependencies import get_db


router = APIRouter()


@router.get("/products", response_model=list[Product])
def get_products(db: Session = Depends(get_db)):
    return db.query(ProductDB).all()


@router.post("/products",response_model=Product)
def create_product(product: Product, db: Session = Depends(get_db)):
    product_db=ProductDB(
    product_id=product.product_id,
    name=product.name,
    price=product.price,
    quantity=product.quantity
    )
    db.add(product_db)
    db.commit()
    db.refresh(product_db)

    return product_db

@router.put("/products/{product_id}",response_model=Product)
def update_product(
    product_id: int,
    updated_product: Product,
    db: Session = Depends(get_db)
):
    product = (
        db.query(ProductDB)
        .filter(ProductDB.product_id == product_id)
        .first()
    )

    if product is None:
        raise HTTPException(
        status_code=404,
        detail="Product not found"
    )

    product.name = updated_product.name
    product.price = updated_product.price
    product.quantity = updated_product.quantity

    db.commit()
    db.refresh(product)

    return product

@router.delete("/products/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    product = (
        db.query(ProductDB)
        .filter(ProductDB.product_id == product_id)
        .first()
    )

    if product is None:
        raise HTTPException(
        status_code=404,
        detail="Product not found"
    )

    db.delete(product)
    db.commit()

    return {
        "message": "Product deleted successfully"
    }