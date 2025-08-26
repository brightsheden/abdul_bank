from ninja import Router
from .schema import (LoginSchema,RegisterSchema, ErrorResponse,LoginResponse, WalletResponse, DepositSchema,
                     TransactionResponse)
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth.hashers import make_password
from .models  import User,Wallet,Transaction
from decimal import Decimal
router = Router()

@router.get("/", response={200: dict})
def home(request):
    data = {
        "message": "hello world",
        "status":"success"
    }

    return data



@router.post('auth/login',auth=None, response={200:LoginResponse, 400:ErrorResponse, 500:ErrorResponse})
def login(request, payload:LoginSchema):
    """login """

    try:
        if '@' in payload.username:
            user = User.objects.filter(email=payload.username).first()
        else:
            user = User.objects.filter(username=payload.username).first()
        if not user:
            return 400, ErrorResponse(message="User not found", code=400)
        if user.check_password(payload.password):
            refresh = RefreshToken.for_user(user)
            return LoginResponse(user=user, access_token=str(refresh.access_token), refresh_token=str(refresh))
        else:
            return 401, ErrorResponse(message="Incorrect password", code=401)
    except Exception as e:
        return 500, ErrorResponse(message="An error occurred", detail=str(e), code=500)




@router.post("/register", auth=None, response={201: LoginResponse, 400: ErrorResponse, 500: ErrorResponse})
def register(request, payload: RegisterSchema):
    """
    User registration
    """
    try:
        if User.objects.filter(username=payload.username).exists():
            return 400, ErrorResponse(message="Username already taken", code=400)
        if User.objects.filter(email=payload.email).exists():
            return 400, ErrorResponse(message="Email already registered", code=400)

        user = User.objects.create(
            username=payload.username,
            email=payload.email,
            password=make_password(payload.password),
            country=payload.country
        )
        Wallet.objects.create(
            user = user
        )

        refresh = RefreshToken.for_user(user)
        return 201, LoginResponse(
            user=user,
            access_token=str(refresh.access_token),
            refresh_token=str(refresh)
        )

    except Exception as e:
        return 500, ErrorResponse(message="An error occurred", detail=str(e), code=500)


#get user wallet
@router.get("user/wallet", response={200:WalletResponse, 400:ErrorResponse, 500:ErrorResponse})
def mywallet(request):
    user = request.auth

    wallet = Wallet.objects.get(user=user)
    return 200, WalletResponse(data=wallet)


#deposit
@router.post('deposit/', response={200:dict, 400:ErrorResponse, 500:ErrorResponse})
def deposit(request, payload:DepositSchema):
   


    user = request.auth
    wallet = Wallet.objects.get(user=user)
    wallet.balance += Decimal(payload.amount)
    wallet.save()

    trx = Transaction.objects.create(
        user=request.auth,
        amount = payload.amount

    )

    return 200, {"message":"deposit successfull"}



#Withdraw
@router.post('withdraw/', response={200:dict, 400:ErrorResponse, 500:ErrorResponse})
def withdraw(request, payload:DepositSchema):
   


    user = request.auth
    wallet = Wallet.objects.get(user=user)
    if wallet.balance < payload.amount:
        return 400, ErrorResponse(message = "insufficient balance")
   
    wallet.balance -= Decimal(payload.amount)
    wallet.save()

    trx = Transaction.objects.create(
        user=request.auth,
        amount = payload.amount,
        trans_type= Transaction.TransactionType.DEBIT


    )

    return 200, {"message":"withdraw successfull"}


#my transactions
@router.get("my_transactions", response={200:TransactionResponse, 400:ErrorResponse, 500:ErrorResponse})
def transactions(request):
    user = request.auth

    trans = Transaction.objects.filter(user=user)
    return 200, TransactionResponse(data=trans)