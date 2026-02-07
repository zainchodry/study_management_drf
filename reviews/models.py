from django.db import models
from django.conf import settings
from assignments.models import Submission

User = settings.AUTH_USER_MODEL


class Review(models.Model):
    submission = models.OneToOneField(Submission, on_delete=models.CASCADE, related_name='review')
    teacher = models.ForeignKey(User, on_delete=models.CASCADE)
    decision = models.CharField(max_length=20, choices=[('approved','Approved'), ('rejected','Rejected')])
    feedback = models.TextField()
    reviewed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.submission.assignment.title


class Notification(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
