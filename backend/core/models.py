from decimal import Decimal
from django.conf import settings
from django.db import models
from django.core.validators import MinValueValidator
class Portfolio(models.Model):
    owner=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,null=True,blank=True)
    name=models.CharField(max_length=100,default="Paper Portfolio")
    cash_balance=models.DecimalField(max_digits=20,decimal_places=8,default=Decimal("10000"))
    currency=models.CharField(max_length=10,default="USDT")
    is_paper=models.BooleanField(default=True)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.name
class Order(models.Model):
    SIDE_CHOICES=[("buy","Buy"),("sell","Sell")]
    portfolio=models.ForeignKey(Portfolio,on_delete=models.CASCADE,related_name="orders")
    symbol=models.CharField(max_length=30)
    side=models.CharField(max_length=4,choices=SIDE_CHOICES)
    quantity=models.DecimalField(max_digits=24,decimal_places=10,validators=[MinValueValidator(Decimal("0.0000000001"))])
    price=models.DecimalField(max_digits=24,decimal_places=10,validators=[MinValueValidator(Decimal("0.0000000001"))])
    fee=models.DecimalField(max_digits=20,decimal_places=10,default=Decimal("0"))
    status=models.CharField(max_length=12,default="filled")
    mode=models.CharField(max_length=10,default="paper")
    created_at=models.DateTimeField(auto_now_add=True)
    class Meta: ordering=["-created_at"]
class Position(models.Model):
    portfolio=models.ForeignKey(Portfolio,on_delete=models.CASCADE,related_name="positions")
    symbol=models.CharField(max_length=30)
    quantity=models.DecimalField(max_digits=24,decimal_places=10,default=Decimal("0"))
    average_entry=models.DecimalField(max_digits=24,decimal_places=10,default=Decimal("0"))
    updated_at=models.DateTimeField(auto_now=True)
    class Meta: constraints=[models.UniqueConstraint(fields=["portfolio","symbol"],name="unique_portfolio_symbol")]
class Strategy(models.Model):
    name=models.CharField(max_length=100)
    symbol=models.CharField(max_length=30,default="BTC/USDT")
    fast_window=models.PositiveIntegerField(default=5)
    slow_window=models.PositiveIntegerField(default=20)
    enabled=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.name
class AuditEvent(models.Model):
    event_type=models.CharField(max_length=60)
    detail=models.JSONField(default=dict,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    class Meta: ordering=["-created_at"]
