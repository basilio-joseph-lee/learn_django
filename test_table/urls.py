from django.urls import path
from .views import getAllUsers

urlpatterns = [
    path('users/', getAllUsers.as_view())
]