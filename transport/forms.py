from django import forms
from .models import Bus, Route

class BusForm(forms.ModelForm):
    class Meta:
        model = Bus
        fields = '__all__'


class RouteForm(forms.ModelForm):
    class Meta:
        model = Route
        fields = '__all__'
