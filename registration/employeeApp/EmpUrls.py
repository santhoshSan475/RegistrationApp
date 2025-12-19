from django.urls import path
from . import empViews

urlpatterns = [
    path("employeeList/",empViews.employeeList,name='list'),
    path("employeeList/<int:id>/",empViews.employeeDelete,name="delete")
]