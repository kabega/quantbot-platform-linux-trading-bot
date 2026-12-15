from django.urls import path
from . import views
urlpatterns=[path("health/",views.health),path("portfolio/",views.portfolio_summary),path("market/ticker/",views.market_ticker),path("orders/",views.OrderList.as_view()),path("orders/create/",views.create_order),path("strategies/",views.StrategyList.as_view())]
