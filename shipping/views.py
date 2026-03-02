from django.shortcuts import render

from .forms import TrackingForm
from .models import Shipment


def home(request):
    return render(request, "shipping/home.html")


def about(request):
    return render(request, "shipping/about.html")


def services(request):
    return render(request, "shipping/services.html")


def track_shipment(request):
    shipment = None
    events = []
    form = TrackingForm(request.GET or None)

    if form.is_valid():
        tracking_number = form.cleaned_data["tracking_number"].strip().upper()
        shipment = Shipment.objects.filter(tracking_number=tracking_number).first()
        if shipment:
            events = shipment.events.all()

    context = {
        "form": form,
        "shipment": shipment,
        "events": events,
        "query": request.GET.get("tracking_number", "").strip(),
    }
    return render(request, "shipping/track_shipment.html", context)
