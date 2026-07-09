from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..dependencies import get_db
from ..models import Inquiry as InquiryDB
from ..schemas import Inquiry

router = APIRouter()


@router.get("/inquiries", response_model=list[Inquiry])
def get_inquiries(db:Session=Depends(get_db)):
    return db.query(InquiryDB).all()

@router.post("/inquiries",response_model=Inquiry)
def create_inquiry(inquiry:Inquiry,db:Session=Depends(get_db)):
    inquirydb=InquiryDB(
        inquiry_id=inquiry.inquiry_id,
        customer_id=inquiry.customer_id,
        product_id=inquiry.product_id,
        quantity=inquiry.quantity,
        status=inquiry.status
    )
    db.add(inquirydb)
    db.commit()
    db.refresh(inquirydb)
    return inquirydb

@router.put("/inquiries/{inquiry_id}",response_model=Inquiry)
def update_inquiry(inquiry_id: int,updated_inquiry: Inquiry,db: Session = Depends(get_db)):
    inquiry=(db.query(InquiryDB).filter(InquiryDB.inquiry_id==inquiry_id).first())


    if inquiry is None:
        raise HTTPException(
            status_code=404,
            detail="Inquiry not found"
        )
    inquiry.quantity=updated_inquiry.quantity
    inquiry.status=updated_inquiry.status

    db.commit()
    db.refresh(inquiry)

    return inquiry

@router.delete("/inquiries/{inquiry_id}")
def delete_inquiry(inquiry_id:int,db:Session=Depends(get_db)):
    inquiry=(db.query(InquiryDB).filter(InquiryDB.inquiry_id==inquiry_id).first())

    if inquiry is None:
        raise HTTPException(
            status_code=404,
            detail="Inquiry not found"
        )
    
    db.delete(inquiry)
    db.commit()

    return {
        "message":"Inquiry deleted successfully"
    }
    
    

