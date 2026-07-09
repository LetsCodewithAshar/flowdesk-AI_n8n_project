from fastapi import APIRouter          # Groups related API endpoints
from fastapi import Depends            # Injects dependencies (e.g., database session)
from fastapi import HTTPException      # Raises HTTP errors (404, 400, etc.)
from sqlalchemy.orm import Session     # Type of the database session
from ..models import Customer as CustomerDB
from ..schemas import Customer
from ..dependencies import get_db


router = APIRouter()


@router.get("/customers",response_model=list[Customer])    # response_model responsible to return list of customers from the database
def get_customers(db:Session=Depends(get_db)):
    return db.query(CustomerDB).all()


@router.post("/customers",response_model=Customer)   # Validates & formats the returned customer response according to the Customer pydantic schema

def create_customer(customer: Customer, db:Session=Depends(get_db)):
    customer_db=CustomerDB(
        id=customer.id,
        name=customer.name,
        email=customer.email
    )
    db.add(customer_db)
    db.commit()
    db.refresh(customer_db)
    return customer_db
    





@router.put("/customers/{customer_id}",response_model=Customer)  # Validates and formats the updated customer response using the Customer Pydantic schema.

def update_customer(
    customer_id: int,
    updated_customer: Customer,
    db: Session = Depends(get_db)
):
    customer = (
        db.query(CustomerDB)
        .filter(CustomerDB.id == customer_id)
        .first()
    )

    if customer is None:
        raise HTTPException(
        status_code=404,
        detail="Customer not found"
    )

    customer.name = updated_customer.name
    customer.email = updated_customer.email

    db.commit()
    db.refresh(customer)

    return customer
    





@router.delete("/customers/{customer_id}")
def delete_customer(customer_id: int, db: Session = Depends(get_db)):
    customer = (
        db.query(CustomerDB)
        .filter(CustomerDB.id == customer_id)
        .first()
    )

    if customer is None:
        raise HTTPException(
        status_code=404,
        detail="Customer not found"
    )

    db.delete(customer)
    db.commit()

    return {
        "message": "Customer deleted successfully"
    }