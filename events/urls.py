
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    CategoryViewSet,
    EventViewSet,
    AttendeeViewSet
)

router = DefaultRouter()

router.register('categories', CategoryViewSet)
router.register('events', EventViewSet)
router.register('attendees', AttendeeViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
