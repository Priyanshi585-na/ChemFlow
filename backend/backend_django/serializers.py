from rest_framework import serializers
from .models import Analysis
from django.contrib.auth.models import User

class AnalysisSerializer(serializers.ModelSerializer):

    class Meta:
        model = Analysis
        fields = [
            "id","created_at","row_count","stats","type_stats"
        ]

