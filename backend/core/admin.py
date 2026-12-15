from django.contrib import admin
from .models import Portfolio,Order,Position,Strategy,AuditEvent
admin.site.register([Portfolio,Order,Position,Strategy,AuditEvent])
