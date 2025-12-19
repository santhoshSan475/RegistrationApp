from django.db import models

# Create your models here.
class employeeModel(models.Model):
    empName = models.CharField(max_length=100)
    empSalary =models.IntegerField()
    phoneNum = models.IntegerField()
    experience = models.CharField(max_length=100)
    def __str__(self):
        return self.empName


