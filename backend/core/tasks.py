from celery import shared_task
from .models import Strategy,AuditEvent
@shared_task
def strategy_heartbeat():
    count=Strategy.objects.filter(enabled=True).count()
    AuditEvent.objects.create(event_type="strategy_heartbeat",detail={"enabled_strategies":count,"execution":"paper-only"})
    return {"enabled_strategies":count,"mode":"paper"}
