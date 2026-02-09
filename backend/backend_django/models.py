from django.db import models

class EquipmentsCsv(models.Model):
    uploaded_at = models.DateTimeField(auto_now_add=True)
    csv_file = models.FileField(upload_to="datasets/")


class Analysis(models.Model):
    csv_file = models.OneToOneField( EquipmentsCsv, on_delete=models.CASCADE, related_name="analysis")
    created_at = models.DateTimeField(auto_now_add=True)
    row_count = models.IntegerField()
    stats = models.JSONField()
    type_stats = models.JSONField(null=True, blank=True)

