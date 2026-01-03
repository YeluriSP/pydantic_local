from pydantic import BaseModel, EmailStr, field_validator

class User(BaseModel):
    name: str
    email: EmailStr
    account_id: int

    @field_validator('account_id')
    @classmethod
    def validate_account_id(cls, value):
        if value <= 0:
            raise ValueError('account_id must be a positive integer')
        return value

user = User(name="Alice", email="alice@example.com", account_id='12345')
print(user.account_id)