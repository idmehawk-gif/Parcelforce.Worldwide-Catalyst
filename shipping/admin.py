from django.contrib import admin

from .models import Shipment, TrackingEvent


class TrackingEventInline(admin.TabularInline):
    model = TrackingEvent
    extra = 1


@admin.register(Shipment)
class ShipmentAdmin(admin.ModelAdmin):
    list_display = (
        "tracking_number",
        "sender_name",
        "recipient_name",
        "origin",
        "destination",
        "current_status",
        "updated_at",
    )
    search_fields = ("tracking_number", "sender_name", "recipient_name", "origin", "destination")
    list_filter = ("current_status", "updated_at")
    inlines = [TrackingEventInline]


@admin.register(TrackingEvent)
class TrackingEventAdmin(admin.ModelAdmin):
    list_display = ("shipment", "location", "description", "event_time")
    search_fields = ("shipment__tracking_number", "location", "description")
    list_filter = ("event_time",)
