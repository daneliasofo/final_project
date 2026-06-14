from rest_framework.routers import DefaultRouter

from .views import (
    EventViewSet,
    CategoryViewSet,
    RegistrationViewSet,
    ReviewViewSet,
)

router = DefaultRouter()

router.register(
    "events",
    EventViewSet,
    basename="events"
)

router.register(
    "categories",
    CategoryViewSet,
    basename="categories"
)

router.register(
    "registrations",
    RegistrationViewSet,
    basename="registrations"
)

router.register(
    "reviews",
    ReviewViewSet,
    basename="reviews"
)

urlpatterns = router.urls
