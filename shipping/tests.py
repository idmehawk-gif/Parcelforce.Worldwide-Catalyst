from datetime import date, timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Shipment, TrackingEvent


class ShipmentTrackingTests(TestCase):
    def setUp(self):
        self.shipment = Shipment.objects.create(
            tracking_number="PFWC123456789",
            sender_name="Catalyst Warehouse",
            recipient_name="Jane Smith",
            origin="Coventry, UK",
            destination="Manchester, UK",
            expected_delivery=date.today() + timedelta(days=2),
            current_status="in_transit",
        )
        TrackingEvent.objects.create(
            shipment=self.shipment,
            location="Coventry Hub",
            description="Shipment departed facility",
            event_time=timezone.now(),
        )

    def test_track_shipment_finds_tracking_number(self):
        response = self.client.get(reverse("track_shipment"), {"tracking_number": "PFWC123456789"})
        self.assertContains(response, "PFWC123456789")
        self.assertContains(response, "Shipment departed facility")

    def test_track_shipment_shows_not_found_message(self):
        response = self.client.get(reverse("track_shipment"), {"tracking_number": "UNKNOWN123"})
        self.assertContains(response, "No shipment found")
