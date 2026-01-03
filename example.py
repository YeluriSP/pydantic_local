from pydantic import BaseModel, Field, field_validator
from typing import Optional, List

# 1
# class ex(BaseModel):
#     age: int
#     name: str

# data = ex(age='30', name='Bob')
# print(data.age)

# 2
# class ex2(BaseModel):
#     data: bool

# data = ex2(data='no')
# print(data.data)

# 3
# class User(BaseModel):
#     name: str
#     age: Optional[int] =    None

# user = User(name="John")
# print(user.age)

# 4
#default values
# class Settings(BaseModel):
#     debug: bool = False

# 5
# Constrained values
# class User(BaseModel):
#     age: int = Field(..., gt=0, lt=150)
#     name: str = Field(..., min_length=4, max_length=100)

# user = User(age=25, name="sai")
# print(user.age, user.name)

# 6
# nested models
# class Address(BaseModel):
#     street: str
#     city: str
#     zip_code: str

# class User(BaseModel):
#     name: str
#     age: Optional[int] = None
#     address: Address

# user = User(name="Alice", age=30, address={"street": "123 Main St", "city": "Wonderland", "zip_code": "12345"})
# print(user.address.city)

# 7
# list
# class User(BaseModel):
#     name: str
#     age: Optional[int] = None
#     hobbies: List[str] 

# user = User(name="Alice", age=30, hobbies=["reading", "swimming"])
# print(user.hobbies)

# 8
class User(BaseModel):
    password: str

    @field_validator('password')
    def validate_password(cls, value):
        if len(value) < 8:
            raise ValueError('Password must be at least 8 characters long')
        if not any(char.isdigit() for char in value):
            raise ValueError('Password must contain at least one digit')
        if not any(char.isupper() for char in value):
            raise ValueError('Password must contain at least one uppercase letter')
        return value
    
user = User(password="Secure")
print("Password is valid:", user.password)