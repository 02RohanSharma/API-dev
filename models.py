from pydantic import BaseModel

class Product(BaseModel):
    srNo: int
    name: str
    description: str
    price: float
    quantity: int 

   