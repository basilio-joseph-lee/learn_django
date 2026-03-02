from django.shortcuts import render
from rest_framework import generics
from rest_framework.exceptions import ValidationError
from .models import branchModel
from .serializers import branchSerializer

# Create your views here.

class getAllBranch(generics.ListCreateAPIView):
    queryset = branchModel.objects.all().order_by('branch_name')
    serializer_class = branchSerializer

    def perform_create(self, serializer):
        # Get the branch name from the validated data
        branch_name = serializer.validated_data.get('branch_name')

        # Check if a branch with the same name already exists
        if branchModel.objects.filter(branch_name=branch_name).exists():
            raise ValidationError({
                "error": f"Branch '{branch_name}' already exists.",
                "explanation": "Duplicate entries are not allowed. Please use a unique branch name."
            })
        
        serializer.save()

class updateBranch(generics.UpdateAPIView):
    queryset = branchModel.objects.all()
    serializer_class = branchSerializer

class deleteBranch(generics.DestroyAPIView):
    queryset = branchModel.objects.all()
    serializer_class = branchSerializer