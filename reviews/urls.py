from rest_framework.routers import DefaultRouter
from .views import ReviewViewSet, NotificationViewSet

router = DefaultRouter()
router.register('reviews', ReviewViewSet, basename='reviews')
router.register('notifications', NotificationViewSet, basename='notifications')

urlpatterns = router.urls
