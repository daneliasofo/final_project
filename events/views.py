from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from .models import (
    Event,
    Category,
    Registration,
    Review
)

from .serializers import (
    EventSerializer,
    CategorySerializer,
    RegistrationSerializer,
    ReviewSerializer
)


class EventViewSet(viewsets.ModelViewSet):

    queryset = Event.objects.all()

    serializer_class = EventSerializer

    permission_classes = [
        IsAuthenticatedOrReadOnly
    ]

    def perform_create(
        self,
        serializer
    ):
        serializer.save(
            organizer=self.request.user
        )


class CategoryViewSet(
    viewsets.ModelViewSet
):

    queryset = Category.objects.all()

    serializer_class = (
        CategorySerializer
    )


class RegistrationViewSet(
    viewsets.ModelViewSet
):

    queryset = (
        Registration.objects.all()
    )

    serializer_class = (
        RegistrationSerializer
    )

    permission_classes = [
        IsAuthenticatedOrReadOnly
    ]

    def perform_create(
        self,
        serializer
    ):

        serializer.save(
            user=self.request.user
        )


class ReviewViewSet(
    viewsets.ModelViewSet
):

    queryset = (
        Review.objects.all()
    )

    serializer_class = (
        ReviewSerializer
    )

    permission_classes = [
        IsAuthenticatedOrReadOnly
    ]

    def perform_create(
        self,
        serializer
    ):

        serializer.save(
            user=self.request.user
        )
