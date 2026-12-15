from decimal import Decimal
from django.db import transaction
from django.core.exceptions import ValidationError
from .models import Position,Order,AuditEvent
FEE_RATE=Decimal("0.001")
@transaction.atomic
def execute_paper_order(*,portfolio,symbol,side,quantity,price):
    if not portfolio.is_paper: raise ValidationError("Only paper portfolios are supported.")
    quantity,price=Decimal(str(quantity)),Decimal(str(price))
    if quantity<=0 or price<=0: raise ValidationError("Quantity and price must be positive.")
    notional=quantity*price; fee=notional*FEE_RATE
    position,_=Position.objects.select_for_update().get_or_create(portfolio=portfolio,symbol=symbol,defaults={"quantity":Decimal("0"),"average_entry":Decimal("0")})
    if side=="buy":
        if portfolio.cash_balance < notional+fee: raise ValidationError("Insufficient paper cash balance.")
        new_qty=position.quantity+quantity
        position.average_entry=((position.quantity*position.average_entry)+notional)/new_qty
        position.quantity=new_qty; portfolio.cash_balance-=notional+fee
    elif side=="sell":
        if position.quantity<quantity: raise ValidationError("Insufficient paper position to sell.")
        position.quantity-=quantity; portfolio.cash_balance+=notional-fee
        if position.quantity==0: position.average_entry=Decimal("0")
    else: raise ValidationError("side must be buy or sell.")
    portfolio.save(update_fields=["cash_balance"]); position.save()
    order=Order.objects.create(portfolio=portfolio,symbol=symbol,side=side,quantity=quantity,price=price,fee=fee,mode="paper")
    AuditEvent.objects.create(event_type="paper_order_filled",detail={"order_id":order.id,"symbol":symbol,"side":side,"quantity":str(quantity),"price":str(price),"fee":str(fee)})
    return order
