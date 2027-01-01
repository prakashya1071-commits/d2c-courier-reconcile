from django.contrib.auth.models import User
from django.db import models
class AuditRun(models.Model):
    weight_overcharge_rs = models.FloatField(default=0)
    rto_overcharge_rs = models.FloatField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    total_orders = models.IntegerField()
    weight_discrepancies = models.IntegerField()
    missing_cod = models.FloatField()
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
