from pydantic import BaseModel, EmailStr

class UserBase(BaseModel):
    email    : EmailStr | None = None
    full_name: str  | None = None

class UserCreate(UserBase):
    email    : EmailStr
    full_name: str
    password : str

class UserUpdate(UserBase):
    password: str | None = None

class UserOut(UserBase):
    id: int

    class Config:
        from_attributes = True