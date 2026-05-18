
from pydantic import BaseModel, Field


class Product(BaseModel):
    # Must be between 1 and 100 characters
    name: str = Field(min_length=1, max_length=100)

    # Must be a non-negative number, default is 0.0
    price: float = Field(default=0.0, ge=0)

    # Internal alias for JSON mapping, hidden from public docs
    sku_id: str = Field(alias="skuId", repr=False)


# Pass data directly as keyword arguments
product_1 = Product(name="Wireless Mouse", price=25.99, skuId="MS-101")
print(product_1)

incoming_data = {
    "name": "Mechanical Keyboard",
    "price": 89.99,
    "skuId": "KB-202"
}

product_2 = Product.model_validate(incoming_data)
print(product_2)
