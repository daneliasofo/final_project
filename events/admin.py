from django.contrib import admin
from .models import (
    Event,
    Category,
    Tag,
    Registration,
    Review,
    EventMedia,
)

admin.site.register(Event)
admin.site.register(Category)
admin.site.register(Tag)
admin.site.register(Registration)
admin.site.register(Review)
admin.site.register(EventMedia)
