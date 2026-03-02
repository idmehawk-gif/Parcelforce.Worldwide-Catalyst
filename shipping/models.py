from django.db import models


class Shipment(models.Model):
    STATUS_CHOICES = [
        ("created", "Created"),
        ("in_transit", "In Transit"),
        ("out_for_delivery", "Out for Delivery"),
        ("delivered", "Delivered"),
        ("exception", "Exception"),
    ]

    tracking_number = models.CharField(max_length=32, unique=True)
    sender_name = models.CharField(max_length=120)
    recipient_name = models.CharField(max_length=120)
    origin = models.CharField(max_length=120)
    destination = models.CharField(max_length=120)
    expected_delivery = models.DateField(null=True, blank=True)
    current_status = models.CharField(max_length=32, choices=STATUS_CHOICES, default="created")
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-updated_at"]

    def __str__(self) -> str:
        return f"{self.tracking_number} - {self.get_current_status_display()}"


class TrackingEvent(models.Model):
    shipment = models.ForeignKey(Shipment, related_name="events", on_delete=models.CASCADE)
    location = models.CharField(max_length=120)
    description = models.CharField(max_length=255)
    event_time = models.DateTimeField()

    class Meta:
        ordering = ["-event_time"]

    def __str__(self) -> str:
        return f"{self.shipment.tracking_number} @ {self.location}"
