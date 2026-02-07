from rest_framework import serializers
from .models import Review, Notification
from assignments.serializers import Submission
from assignments.serializers import *

class ReviewSerializer(serializers.ModelSerializer):
    submission = serializers.PrimaryKeyRelatedField(
        queryset=Submission.objects.all()
    )
    submission_detail = SubmissionSerializer(
        source="submission", read_only=True
    )

    class Meta:
        model = Review
        fields = "__all__"


class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = '__all__'
