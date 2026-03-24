from django import forms
from .models import Contact

class ContactForm(forms.ModelForm):

    DESTINATION_CHOICES = [
        ('kerala', 'Kerala'),
        ('ooty', 'Ooty'),
        ('kodaikanal', 'Kodaikanal'),
        ('goa', 'Goa'),
    ]

    TRAVELLER_CHOICES = [
        ('1', 'Solo'),
        ('2', 'Couple'),
        ('family', 'Family'),
    ]

    TOUR_CHOICES = [
        ('adventure', 'Adventure'),
        ('honeymoon', 'Honeymoon'),
        ('family', 'Family'),
    ]

    destination = forms.ChoiceField(choices=DESTINATION_CHOICES, required=False)
    travellers = forms.ChoiceField(choices=TRAVELLER_CHOICES, required=False)
    tour_type = forms.CharField(required=False)

    class Meta:
        model = Contact
        fields = '__all__'