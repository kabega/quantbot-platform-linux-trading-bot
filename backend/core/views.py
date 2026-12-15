from decimal import Decimal
from django.conf import settings
from django.core.exceptions import ValidationError
from rest_framework import generics,status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Portfolio,Order,Strategy
from .serializers import OrderSerializer,StrategySerializer
from .trading import execute_paper_order
from .exchanges import fetch_ticker
def get_default_portfolio():
    p,_=Portfolio.objects.get_or_create(name="Default Paper Portfolio",is_paper=True,defaults={"cash_balance":Decimal(settings.STARTING_CASH),"currency":"USDT"})
    return p
@api_view(["GET"])
def health(request): return Response({"status":"ok","service":"quantbot-api","trading_mode":"paper"})
@api_view(["GET"])
def portfolio_summary(request):
    p=get_default_portfolio()
    positions=[{"symbol":x.symbol,"quantity":str(x.quantity),"average_entry":str(x.average_entry)} for x in p.positions.all()]
    return Response({"id":p.id,"name":p.name,"cash_balance":str(p.cash_balance),"currency":p.currency,"mode":"paper","positions":positions,"orders_count":p.orders.count()})
@api_view(["GET"])
def market_ticker(request):
    try: return Response(fetch_ticker(request.query_params.get("exchange","binance"),request.query_params.get("symbol","BTC/USDT")))
    except Exception as exc: return Response({"error":str(exc)},status=status.HTTP_502_BAD_GATEWAY)
class OrderList(generics.ListAPIView):
    serializer_class=OrderSerializer
    def get_queryset(self): return Order.objects.filter(portfolio=get_default_portfolio())
@api_view(["POST"])
def create_order(request):
    if not settings.PAPER_TRADING: return Response({"error":"Paper trading must remain enabled in this release."},status=403)
    serializer=OrderSerializer(data=request.data); serializer.is_valid(raise_exception=True); data=serializer.validated_data
    try: order=execute_paper_order(portfolio=get_default_portfolio(),**data)
    except ValidationError as exc: return Response({"error":str(exc)},status=400)
    return Response(OrderSerializer(order).data,status=201)
class StrategyList(generics.ListCreateAPIView):
    queryset=Strategy.objects.all()
    serializer_class=StrategySerializer
