from django.urls import path
from .views import StudentLogin
from .views import DashboardView

urlpatterns = [
    path('login/', StudentLogin.as_view()),
     path('dashboard/', DashboardView.as_view()),
]