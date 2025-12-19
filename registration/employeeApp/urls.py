from django.urls import path
from . import views

urlpatterns = [
    path("employee/",views.employeeListCreate.as_view()),
    path("employee/<int:pk>/",views.employeeUpdateDelete.as_view())
]