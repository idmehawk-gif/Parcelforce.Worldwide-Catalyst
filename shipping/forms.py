from django import forms


class TrackingForm(forms.Form):
    tracking_number = forms.CharField(
        max_length=32,
        label="Tracking Number",
        widget=forms.TextInput(
            attrs={
                "placeholder": "Enter tracking number (e.g. PFWC123456789)",
                "class": "form-input",
            }
        ),
    )
