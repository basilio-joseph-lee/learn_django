from rest_framework import serializers
from .models import TestTable

class testTableSerializer(serializers.ModelSerializer):
    class Meta:
        model = TestTable
        fields = ['username ', 'password']