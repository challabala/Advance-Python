from pydantic import BaseModel


class Employee(BaseModel):
    name: str
    id: int
    department: str

# obj = Employee(name="Balaji",id=123,department="CSM")
# print(obj)


obj = Employee(**{"name": "Balaji", "id": 123, "department": "CSM"})
print(obj)
