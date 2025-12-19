import requests
from django.shortcuts import render,redirect

API_URL = 'http://127.0.0.1:8000/api/v1/employee/'

def employeeList(request):
    empdata = requests.get(API_URL).json()
    return render(request,"employeeTable.html",{"empdata":empdata})


def employeeDelete(request,id):
    API = 'http://127.0.0.1:8000/api/v1/employee/'
    requests.delete(f"{API}{id}/")
    return redirect("/employee/employeeList/")





