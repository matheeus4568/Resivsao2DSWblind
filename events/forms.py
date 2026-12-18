from django import forms
from django.core.exceptions import ValidationError
from .models import Event, Ticket
from django.forms import inlineformset_factory


class EventModelForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title', 'date', 'capacity', 'is_online', 'link', 'banner']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'banner': forms.FileInput()
        }
    
    def clean_title(self):
        return self.cleaned_data.get('title').strip()
    
    def clean(self):
        self.cleaned_data = super().clean()
        online = self.cleaned_data.get('is_online')
        link = self.cleaned_data.get('link')
        
        if online and not link:
            raise ValidationError("O link é obrigatório para eventos online.")
        return

TicketFormSet = inlineformset_factory(
    Event,
    Ticket,
    fields=['name', 'price'],
    extra=1,
    min_num=1,
    validate_min=True,
    can_delete=True
)