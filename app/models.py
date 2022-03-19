from pydantic import BaseModel

class Item(BaseModel):
    sku: str
    title: str
    price_cents: int
