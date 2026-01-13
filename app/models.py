from django.db import models


# Create your models here.
class Student(models.Model):
    CITY_CHOICES = (("P", "Pune"), ("N", "Nashik"))
    Student_name = models.CharField(max_length=100, null=False)
    City = models.CharField(max_length=100, choices=CITY_CHOICES)
    Address = models.TextField()
    # Birth_Date = models.DateField()
    # Is_Active = models.BooleanField(default=True)
