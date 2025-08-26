from django.contrib import admin
from .models import User,Transaction, Wallet
# Register your models here.

admin.site.register(User)
admin.site.register(Wallet)
admin.site.register(Transaction)
