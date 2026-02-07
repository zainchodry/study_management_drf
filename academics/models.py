from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL


class Attendance(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.CharField(max_length=10, choices=[('present','Present'), ('absent','Absent')])

    class Meta:
        unique_together = ('student', 'date')


class Grade(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    assignment = models.ForeignKey('assignments.Assignment', on_delete=models.CASCADE)
    score = models.IntegerField()
    remarks = models.TextField(blank=True)
