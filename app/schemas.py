from pydantic import BaseModel, EmailStr, Field


class UserBase(BaseModel):
    username: str = Field(min_length=3, max_length=30)
    email: EmailStr
    age: int = Field(ge=18, le=120)
    phone: str = Field(min_length=10, max_length=15)
    country: str = "Ukraine"
    role: str = "user"


class UserCreate(UserBase):
    password: str = Field(min_length=6)


class UserUpdate(UserBase):
    pass


class UserResponse(UserBase):
    id: int
    role: str

    class Config:
        from_attributes = True

class ProductBase(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    description: str | None = None
    price: int = Field(gt=0)
    quantity: int = Field(ge=0)


class ProductCreate(ProductBase):
    pass


class ProductUpdate(ProductBase):
    pass


class ProductResponse(ProductBase):
    id: int

    class Config:
        from_attributes = True