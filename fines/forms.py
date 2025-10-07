from django import forms
from .models import IssuedFine, FineTicket
from accounts.models import Driver
from django.core.exceptions import ValidationError

class FineTicketForm(forms.ModelForm):
    class Meta:
        model = FineTicket
        fields = ['fine_id', 'section_of_act', 'provision', 'fine_amount']
        widgets = {
            'fine_id': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., 100, 101, 102'}),
            'section_of_act': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Section 32, Section 128B'}),
            'provision': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Enter the provision description'}),
            'fine_amount': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0', 'placeholder': 'Enter fine amount'}),
        }
    
    def clean_fine_id(self):
        fine_id = self.cleaned_data.get('fine_id')
        if not fine_id:
            raise ValidationError('Fine ID is required.')
        
        # Check if fine_id already exists (only for new instances)
        if not self.instance.pk and FineTicket.objects.filter(fine_id=fine_id).exists():
            raise ValidationError('A fine ticket with this ID already exists.')
        
        return fine_id
    
    def clean_fine_amount(self):
        fine_amount = self.cleaned_data.get('fine_amount')
        if fine_amount <= 0:
            raise ValidationError('Fine amount must be greater than zero.')
        return fine_amount

class IssuedFineForm(forms.ModelForm):
    class Meta:
        model = IssuedFine
        fields = ['license_id', 'vehicle_no', 'class_of_vehicle', 'place', 'court', 'provisions', 'total_amount']
        widgets = {
            'license_id': forms.Select(attrs={'class': 'form-control'}),
            'vehicle_no': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Vehicle Number'}),
            'class_of_vehicle': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Class of Vehicle'}),
            'place': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Place of Violation'}),
            'court': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Court'}),
            'provisions': forms.Select(attrs={'class': 'form-control'}),
            'total_amount': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Fine Amount', 'readonly': 'readonly'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Set choices for license_id
        self.fields['license_id'].queryset = Driver.objects.all()
        self.fields['license_id'].empty_label = "Select Driver"
        
        # Set choices for provisions
        self.fields['provisions'].queryset = FineTicket.objects.all()
        self.fields['provisions'].empty_label = "Select Provision"
    
    def clean_vehicle_no(self):
        vehicle_no = self.cleaned_data.get('vehicle_no')
        if not vehicle_no:
            raise ValidationError('Vehicle number is required.')
        return vehicle_no.upper()
    
    def clean_total_amount(self):
        total_amount = self.cleaned_data.get('total_amount')
        if total_amount <= 0:
            raise ValidationError('Fine amount must be greater than zero.')
        return total_amount
