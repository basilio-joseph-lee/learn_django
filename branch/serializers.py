from rest_framework import serializers
from .models import branchModel

class branchSerializer(serializers.ModelSerializer):
    class Meta:
        model = branchModel
        fields = '__all__'