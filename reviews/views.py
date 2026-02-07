from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from .models import Review, Notification
from .serializers import ReviewSerializer, NotificationSerializer
from assignments.models import Submission

class ReviewViewSet(ModelViewSet):
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        review = serializer.save(teacher=self.request.user)
        submission = review.submission
        submission.status = review.decision
        submission.save()

        Notification.objects.create(
            user=submission.student,
            message=f"Your work was {review.decision}"
        )


class NotificationViewSet(ModelViewSet):
    serializer_class = NotificationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Notification.objects.filter(user=self.request.user)
