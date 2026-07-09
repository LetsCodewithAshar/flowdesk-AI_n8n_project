#Creating pydantic schema that validates incoming and outgoing data in defined structure and sends to sqlalchemy for data operations.

from pydantic import BaseModel
from pydantic import Field
from pydantic import EmailStr

class Product(BaseModel):
    product_id: int
    name: str
    price: int = Field(gt=0)
    quantity: int = Field(ge=0)

class Customer(BaseModel):
    id: int
    name: str = Field(min_length=3)
    email: EmailStr


class Inquiry(BaseModel):
    inquiry_id: int
    customer_id: int
    product_id: int
    quantity: int = Field(gt=0)
    status: str




