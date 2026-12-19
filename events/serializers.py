
from rest_framework import serializers
from .models import Category, Event, Attendee


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'


class EventSerializer(serializers.ModelSerializer):
    organizer_email = serializers.EmailField(
        source='organizer.email',
        read_only=True
    )

    category_name = serializers.CharField(
        source='category.name',
        read_only=True
    )

    class Meta:
        model = Event
        fields = '__all__'
        read_only_fields = ('organizer', 'created_at', 'updated_at')


class AttendeeSerializer(serializers.ModelSerializer):
    user_email = serializers.EmailField(
        source='user.email',
        read_only=True
    )

    class Meta:
        model = Attendee
        fields = '__all__'
