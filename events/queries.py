
from django.db.models import Q, F, Count
from .models import Event


# 1. Optimize active event queries
def get_active_events():
    return Event.objects.filter(
        is_active=True
    ).select_related(
        'category',
        'organizer'
    )


# 2. Q objects: Price below $50 OR Web Development
def get_cheap_or_webdev_events():
    return Event.objects.filter(
        Q(price__lt=50) |
        Q(category__slug='web-dev')
    )


# 3. F expressions: Events exceeding capacity
def get_over_capacity_events():
    return Event.objects.annotate(
        registered_attendees=Count('attendee_records')
    ).filter(
        registered_attendees__gt=F('max_capacity')
    )
