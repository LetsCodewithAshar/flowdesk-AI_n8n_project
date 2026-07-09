from fastapi import FastAPI

from .router import products, customers, inquiries


app = FastAPI()

app.include_router(products.router)
app.include_router(customers.router)
app.include_router(inquiries.router)


    



    