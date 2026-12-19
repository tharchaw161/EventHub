
from django.contrib import admin
from .models import Category, Event, Attendee


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'slug')
    search_fields = ('name', 'slug')


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'category',
        'organizer',
        'price',
        'max_capacity',
        'is_active',
    )

    list_filter = ('category', 'is_active')
    search_fields = ('title', 'location')


@admin.register(Attendee)
class AttendeeAdmin(admin.ModelAdmin):
    list_display = ('id', 'event', 'user', 'registered_at')
    search_fields = ('user__email', 'event__title')