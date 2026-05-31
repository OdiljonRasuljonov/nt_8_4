from django.db import models


class Course(models.Model):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['-pk']


class Student(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=9)
    age = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    course = models.ForeignKey(Course, on_delete=models.SET_NULL, null=True)


    def __str__(self):
        return f"{self.first_name} {self.last_name}"