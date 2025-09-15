from pydantic import BaseModel,field_validator,model_validator,computed_field
from typing import List,Dict,Optional
class User(BaseModel):
    id: int
    name: str
    email: str
    is_active: bool

class cart(BaseModel):
    user_id: int
    item : List[str]
    quantity: Dict[str,int]

class blogpost(BaseModel):
    title: str
    content: str
    image_url: Optional[str] = None

input_data = {
    "id": "11",
    "name": "Bhaumik",
    "email": "abc123@gmail.com",
    "is_active": True}    

print(User(**input_data))



class USer(BaseModel):
    username: str

    @field_validator('username')
    def validate_username(cls,v):
        if len(v) < 5:
            raise ValueError("Username must be at least 5 characters long")
        return v

class signup_data(BaseModel):
    password: str
    confirm_password: str

    @model_validator(mode='after')
    def password_validte(cls,model):
        if model.password != model.confirm_password:
            raise ValueError("Password and Confirm Password do not match")
        return model

class Product(BaseModel):
    price : float
    quantity: int


    @computed_field
    @property
    def total_price(self) -> float:
        return self.price * self.quantity
    



# nested model 

class Address(BaseModel):
    street: str
    city: str
    zip_code: str

class Customer(BaseModel):
    id: int
    name: str
    address: Address    