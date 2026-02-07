from rest_framework.routers import DefaultRouter
from .views import AttendanceViewSet, GradeViewSet

router = DefaultRouter()
router.register('attendance', AttendanceViewSet)
router.register('grades', GradeViewSet)

urlpatterns = router.urls
