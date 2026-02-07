from rest_framework import serializers
from .models import Assignment, Submission

class AssignmentSerializer(serializers.ModelSerializer):
    teacher = serializers.StringRelatedField(read_only=True)
    class Meta:
        model = Assignment
        fields = '__all__'
        read_only_fields = ['teacher', 'status']


class SubmissionSerializer(serializers.ModelSerializer):
    student = serializers.StringRelatedField(read_only=True)
    class Meta:
        model = Submission
        fields = '__all__'
        read_only_fields = ['student', 'status']
