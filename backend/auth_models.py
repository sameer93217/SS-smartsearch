from pydantic import BaseModel, EmailStr, Field, validator
from typing import Optional
from datetime import datetime
import re

class UserBase(BaseModel):
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    name: str
    
    @validator('phone')
    def validate_phone(cls, v):
        if v:
            # Remove spaces and special characters
            cleaned = re.sub(r'[^0-9+]', '', v)
            # Check if it's a valid format (10 digits or with country code)
            if not re.match(r'^\+?[1-9]\d{9,14}$', cleaned):
                raise ValueError('Invalid phone number format')
            return cleaned
        return v
    
    @validator('email', always=True)
    def check_email_or_phone(cls, v, values):
        if not v and not values.get('phone'):
            raise ValueError('Either email or phone must be provided')
        return v

class UserCreate(UserBase):
    password: str
    
    @validator('password')
    def validate_password(cls, v):
        if len(v) < 6:
            raise ValueError('Password must be at least 6 characters long')
        return v

class UserLogin(BaseModel):
    identifier: str  # Can be email or phone
    password: str

class UserResponse(BaseModel):
    user_id: str
    email: Optional[str]
    phone: Optional[str]
    name: str
    created_at: datetime

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse

class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None

class PasswordChange(BaseModel):
    old_password: str
    new_password: str
    
    @validator('new_password')
    def validate_new_password(cls, v):
        if len(v) < 6:
            raise ValueError('Password must be at least 6 characters long')
        return v
