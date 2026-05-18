from pydantic import BaseModel


class Tool(BaseModel):
    name: str
    price: float


tool = Tool(name="Hammer", price=15.99)

# 1. Serialize to Dictionary
print(tool.model_dump())
# Output: {'name': 'Hammer', 'price': 15.99}

# 2. Serialize to JSON String
print(tool.model_dump_json())
# Output: '{"name":"Hammer","price":15.99}'


class UserProfile(BaseModel):
    username: str
    email: str
    password_hash: str


user = UserProfile(username="alice", email="a@b.com",
password_hash="secret123")

# Hide the password hash when exporting
public_data = user.model_dump(exclude={"password_hash"})
# Output: {'username': 'alice', 'email': 'a@b.com'}

# Export only the email
contact_only = user.model_dump(include={"email"})
# Output: {'email': 'a@b.com'}
