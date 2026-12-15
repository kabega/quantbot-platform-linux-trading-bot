from decimal import Decimal
from django.test import TestCase
from .models import Portfolio,Position
from .trading import execute_paper_order
class PaperTradingTests(TestCase):
    def test_buy_then_sell(self):
        p=Portfolio.objects.create(name="test",cash_balance=Decimal("1000"),is_paper=True)
        execute_paper_order(portfolio=p,symbol="BTC/USDT",side="buy",quantity="0.01",price="100")
        p.refresh_from_db()
        self.assertLess(p.cash_balance,Decimal("1000"))
        pos=Position.objects.get(portfolio=p,symbol="BTC/USDT")
        self.assertEqual(pos.quantity,Decimal("0.01"))
        execute_paper_order(portfolio=p,symbol="BTC/USDT",side="sell",quantity="0.01",price="110")
        pos.refresh_from_db()
        self.assertEqual(pos.quantity,Decimal("0"))
