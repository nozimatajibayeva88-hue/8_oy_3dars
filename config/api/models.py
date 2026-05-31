from django.db import models

class Courses(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
      return  self.name

class Students(models.Model):
    full_name = models.CharField(max_length=100)
    address = models.CharField(max_length=100)
    age = models.IntegerField()
    course = models.ForeignKey(Courses, on_delete=models.CASCADE)

    def __str__(self):
       return self.full_name

