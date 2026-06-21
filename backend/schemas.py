from pydantic import BaseModel,EmailStr
from datetime import datetime
from typing import List, Optional


class UserRegister(BaseModel):
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email:EmailStr
    password:str

class UserResponse(BaseModel):
    id: str
    email: str
    created_at: datetime

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str


class WatchlistAdd(BaseModel):
    symbol: str
    asset_type: str

class WatchlistResponse(BaseModel):
    id: str
    symbol: str
    added_at: datetime

    class Config:
        from_attributes = True



class Alertcreate(BaseModel):
    symbol: str
    target_price: float
    contition: str

class AlertResponse(BaseModel):
    id:str
    symbol:str
    target_price:float
    condition:str
    is_triggered: bool
    created_at: datetime

    class Config:
        from_attributes = True


class PriceResponse(BaseModel):
    symbol: str
    price: float
    change_pct: Optional[float]
    volume: Optional[int]


