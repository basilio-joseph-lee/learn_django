from django.urls import path
from .views import getAllBranch, updateBranch,deleteBranch

urlpatterns = [
    path('branch/', getAllBranch.as_view()),
    path('branch/update/<int:pk>/', updateBranch.as_view()),
    path('branch/delete/<int:pk>/', deleteBranch.as_view())
]   