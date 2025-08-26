from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    """
    Custom user model that extends the default Django user model.
    """
    # You can add additional fields here if needed
    phone_number = models.CharField(max_length=13, blank=True, null=True)
    profile_photo = models.ImageField(blank=True, null=True)
    country = models.CharField(max_length=30, blank=True, null=True)

    def __str__(self):
        return self.email
    

class Wallet(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    balance = models.DecimalField(default=0, decimal_places=2, max_digits=11)
    cashback = models.DecimalField(default=0, decimal_places=2, max_digits=11)
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True)



class Transaction(models.Model):
    class TransactionType(models.TextChoices):
        DEBIT ='DEBIT'
        CREDIT = 'CREDIT'
        AIRTIME = 'AIRTIME'
        DATA = 'DATA'
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    amount = models.DecimalField(decimal_places=2, max_digits=11, blank=True, null=True)
    trans_type = models.CharField(max_length=12, choices=TransactionType.choices, default=TransactionType.CREDIT)
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True)

