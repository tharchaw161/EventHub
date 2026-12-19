
from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend

from .models import Category, Event, Attendee
from .serializers import (
    CategorySerializer,
    EventSerializer,
    AttendeeSerializer
)


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.select_related(
        'category',
        'organizer'
    ).all()

    serializer_class = EventSerializer

    filter_backends = [DjangoFilterBackend]

    filterset_fields = [
        'category',
        'category__slug',
        'price',
        'is_active',
    ]


class AttendeeViewSet(viewsets.ModelViewSet):
    queryset = Attendee.objects.select_related(
        'event',
        'user'
    ).all()

    serializer_class = AttendeeSerializer
