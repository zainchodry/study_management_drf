from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Count
from accounts.models import User
from assignments.models import Assignment, Submission


class DashboardView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        data = {}

        if user.role == 'admin':
            data = {
                "total_users": User.objects.count(),
                "teachers": User.objects.filter(role='teacher').count(),
                "students": User.objects.filter(role='student').count(),
                "total_assignments": Assignment.objects.count(),
                "total_submissions": Submission.objects.count(),
                "approved": Submission.objects.filter(status='approved').count(),
                "rejected": Submission.objects.filter(status='rejected').count(),
                "pending": Submission.objects.filter(status='submitted').count(),
            }

        elif user.role == 'teacher':
            data = {
                "my_assignments": Assignment.objects.filter(teacher=user).count(),
                "submissions_received": Submission.objects.filter(assignment__teacher=user).count(),
                "approved": Submission.objects.filter(assignment__teacher=user, status='approved').count(),
                "rejected": Submission.objects.filter(assignment__teacher=user, status='rejected').count(),
                "pending": Submission.objects.filter(assignment__teacher=user, status='submitted').count(),
            }

        elif user.role == 'student':
            data = {
                "total_assignments": Assignment.objects.count(),
                "my_submissions": Submission.objects.filter(student=user).count(),
                "approved": Submission.objects.filter(student=user, status='approved').count(),
                "rejected": Submission.objects.filter(student=user, status='rejected').count(),
                "pending": Submission.objects.filter(student=user, status='submitted').count(),
            }

        return Response(data)
