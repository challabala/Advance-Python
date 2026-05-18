from __future__ import annotations

from pydantic import BaseModel, Field, ValidationError, field_validator


class Employee(BaseModel):
    name: str = Field(min_length=1, max_length=50)
    id: int = Field(gt=0)
    department: str

    @field_validator("department")
    @classmethod
    def normalize_department(cls, value: str) -> str:
        return value.strip().upper()


class Product(BaseModel):
    name: str
    sku_id: str = Field(alias="skuId")


if __name__ == "__main__":
    emp = Employee(name="Balaji", id=123, department=" csm ")
    print("Employee:", emp)

    prod = Product.model_validate({"name": "Mouse", "skuId": "MS-101"})
    print("Product:", prod)
    print("Dump with alias:", prod.model_dump(by_alias=True))

    try:
        Employee(name="", id=-1, department="  ")
    except ValidationError as e:
        print("\nValidationError:")
        print(e)

