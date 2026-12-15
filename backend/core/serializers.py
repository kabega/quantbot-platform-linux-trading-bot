from rest_framework import serializers
from .models import Order,Strategy
class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model=Order
        fields=["id","symbol","side","quantity","price","fee","status","mode","created_at"]
        read_only_fields=["id","fee","status","mode","created_at"]
class StrategySerializer(serializers.ModelSerializer):
    class Meta:
        model=Strategy
        fields="__all__"
        read_only_fields=["id","created_at"]
    def validate(self,attrs):
        if attrs.get("fast_window",5)>=attrs.get("slow_window",20):
            raise serializers.ValidationError("fast_window must be smaller than slow_window.")
        return attrs
