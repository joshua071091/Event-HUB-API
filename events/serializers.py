from rest_framework import serializers
from .models import Event, Reservation

class EventSerializer(serializers.ModelSerializer):
    reservations_count = serializers.SerializerMethodField()

    class Meta:
        model = Event
        fields = '__all__'

    def get_reservations_count(self, obj):
        return obj.reservations.filter(status='confirmed').count()

    def validate(self, data):
        available_seats = data.get('available_seats', getattr(self.instance, 'available_seats', 0))
        total_seats = data.get('total_seats', getattr(self.instance, 'total_seats', 0))
        if available_seats > total_seats:
            raise serializers.ValidationError("available_seats cannot exceed total_seats")
        return data


class ReservationSerializer(serializers.ModelSerializer):

    class Meta:
        model = Reservation
        fields = '__all__'
        read_only_fields = ['status', 'created_at']

    def validate_seats_reserved(self, value):
        if value < 1:
            raise serializers.ValidationError("Must reserve at least 1 seat")
        return value

    def validate(self, data):
        event = data.get('event', getattr(self.instance, 'event', None))
        
        if event and event.status not in ['upcoming', 'ongoing']:
            raise serializers.ValidationError("Event not open for booking")

        seats_reserved = data.get('seats_reserved', getattr(self.instance, 'seats_reserved', 0))
        if event and seats_reserved > event.available_seats:
            raise serializers.ValidationError(
                f"Only {event.available_seats} seats available"
            )

        return data

    def create(self, validated_data):
        event = validated_data['event']
        event.available_seats -= validated_data['seats_reserved']
        event.save()

        return Reservation.objects.create(**validated_data)