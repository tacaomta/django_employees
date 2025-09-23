from django.db import models
from django.urls import reverse

class Department(models.Model):
    name = models.CharField(max_length=30)
    description = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.name


class Employee(models.Model):
    avatar = models.ImageField(upload_to='employee_pics', default='default.png')
    name = models.CharField(max_length=30)
    birthdate = models.DateField(null=True, blank=True)
    email = models.EmailField(null=True, blank=True)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    description = models.TextField(null=True, blank=True)


    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse("employees-detail", kwargs={"pk":self.pk})