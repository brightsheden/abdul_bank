from ninja import Schema,ModelSchema
from typing import Optional, Any
from .models import *


class  LoginSchema(Schema):
    username:str 
    password: str


class  RegisterSchema(Schema):
    username:str 
    email:str | None =None
    first_name:str | None = None
    country: str | None = None
    password: str

class UserSchema(ModelSchema):
    class Meta:
        model = User
        fields = ['username','email','phone_number',"country"]

class WalletSchema(ModelSchema):
    class Meta:
        model = Wallet
        fields = ["balance",'cashback']


class LoginResponse(Schema):
    user: UserSchema
    access_token: str
    refresh_token: str

class ErrorResponse(Schema):
    message: str | None = "An error occured"
    code: int | None = 500
    detail: str | None = None


class BaseResponseSchema(Schema):
    success: bool = True
    data: Optional[Any] = None
    message: Optional[str] = None


class WalletResponse(BaseResponseSchema):
    data: WalletSchema | None = None

class DepositSchema(Schema):
    amount : float

class TranactionSchema(ModelSchema):
    user:UserSchema
    class Meta:
        model = Transaction
        fields = ["user","amount","trans_type"]

class TransactionResponse(BaseResponseSchema):
    data: list[TranactionSchema] | None = None