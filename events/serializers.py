from rest_framework import serializers

from .models import (
    Event,
    Category,
    Registration,
    Review
)


class CategorySerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = Category

        fields = "__all__"


class EventSerializer(
    serializers.ModelSerializer
):

    organizer = serializers.ReadOnlyField(
        source="organizer.username"
    )

    class Meta:

        model = Event

        fields = "__all__"

        read_only_fields = [
            "created_at",
            "organizer"
        ]


class RegistrationSerializer(
    serializers.ModelSerializer
):

    user = serializers.ReadOnlyField(
        source="user.username"
    )

    class Meta:

        model = Registration

        fields = "__all__"

        read_only_fields = [
            "user",
            "registered_at"
        ]


class ReviewSerializer(
    serializers.ModelSerializer
):

    user = serializers.ReadOnlyField(
        source="user.username"
    )

    class Meta:

        model = Review

        fields = "__all__"

        read_only_fields = [
            "user",
            "created_at"
        ]
