from pydantic import BaseModel,Field,computed_field,field_validator,model_validator
from typing import List,Dict,Optional

class Product(BaseModel):
    id: int
    name: str
    price: float
    in_stock: bool


class employee(BaseModel):
    id: int
    name: str = Field(...,
                min_length=2,
                max_length=3,
                description= "Name must be between 2 and 3 characters")
    
    department: Optional[str] = 'General'
    salary: float = Field(..., gt=10000, description="Salary must be greater than 0")

# input_data = {
#     "id": 1,
#     "name": "bha",
#     "department": "it",
#     "salary": 100000
# }

# print(employee(**input_data))



class Booking(BaseModel):
    user_id: int
    room_id: int
    nights : int = Field(...,gt=1,description="nights will be grater than 1")
    # @field_validator('nights')
    # def validate_nights(cls,v):
    #     if v <= 1:
    #         raise ValueError("Nights must be at least 1")
    #     return v
    rate_per_night : float
    

    @computed_field
    @property
    def total_amount(self) -> float:
        return self.nights * self.rate_per_night

input_data = {
    "user_id": 1,
    "room_id": 101,
    "nights": 3,
    "rate_per_night": 15.0
    }

print(Booking(**input_data))