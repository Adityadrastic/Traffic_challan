from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import authenticate
from .models import User, Admin, TPO, Driver, MTD, RevenueLicense
from django.core.exceptions import ValidationError
from django.utils import timezone
from datetime import date

class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    user_type = forms.ChoiceField(choices=User.USER_TYPE_CHOICES)
    
    class Meta:
        model = User
        fields = ('email', 'username', 'user_type', 'password1', 'password2')
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise ValidationError('This email is already registered.')
        return email

class AdminRegistrationForm(forms.ModelForm):
    class Meta:
        model = Admin
        fields = ['admin_name']

class TPORegistrationForm(forms.ModelForm):
    class Meta:
        model = TPO
        fields = ['police_id', 'officer_name', 'police_station', 'court']
        widgets = {
            'police_id': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Police ID (e.g., P12345)'}),
            'officer_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Officer Full Name'}),
            'police_station': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Police Station Name'}),
            'court': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Court Name'}),
        }
    
    def clean_police_id(self):
        police_id = self.cleaned_data.get('police_id')
        if TPO.objects.filter(police_id=police_id).exists():
            raise ValidationError('This Police ID is already registered.')
        return police_id

class DriverRegistrationForm(forms.ModelForm):
    class Meta:
        model = Driver
        fields = ['license_id', 'driver_name', 'home_address', 'license_issue_date', 'license_expire_date', 'class_of_vehicle']
        widgets = {
            'license_id': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter License ID (e.g., B1234567)'}),
            'driver_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Driver Full Name'}),
            'home_address': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Enter Complete Home Address'}),
            'license_issue_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'license_expire_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'class_of_vehicle': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., A1,A,B1,B,G1'}),
        }
    
    def clean_license_id(self):
        license_id = self.cleaned_data.get('license_id')
        if Driver.objects.filter(license_id=license_id).exists():
            raise ValidationError('This License ID is already registered.')
        return license_id
    
    def clean_license_expire_date(self):
        expire_date = self.cleaned_data.get('license_expire_date')
        if expire_date and expire_date <= date.today():
            raise ValidationError('License expiry date must be in the future.')
        return expire_date

class RevenueLicenseForm(forms.ModelForm):
    class Meta:
        model = RevenueLicense
        fields = ['vehicle_no', 'reference_no', 'vehicle_type', 'fuel_type', 'owner_name', 'owner_address', 'issue_date', 'expire_date']
        widgets = {
            'issue_date': forms.DateInput(attrs={'type': 'date'}),
            'expire_date': forms.DateInput(attrs={'type': 'date'}),
        }
    
    def clean_vehicle_no(self):
        vehicle_no = self.cleaned_data.get('vehicle_no')
        if RevenueLicense.objects.filter(vehicle_no=vehicle_no).exists():
            raise ValidationError('This Vehicle Number is already registered.')
        return vehicle_no
    
    def clean_reference_no(self):
        reference_no = self.cleaned_data.get('reference_no')
        if RevenueLicense.objects.filter(reference_no=reference_no).exists():
            raise ValidationError('This Reference Number is already registered.')
        return reference_no

class UserLoginForm(AuthenticationForm):
    # Django's AuthenticationForm expects a field named 'username'. Our custom user uses email as USERNAME_FIELD.
    username = forms.EmailField(
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
        label='Email'
    )
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Password'}))

    def confirm_login_allowed(self, user):
        # Enforce verification status before allowing login
        if getattr(user, 'status', None) != 'verified':
            raise ValidationError('Account not verified. Please complete verification before logging in.')

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.first_name:
            self.fields['first_name'].initial = self.instance.first_name
        if self.instance.last_name:
            self.fields['last_name'].initial = self.instance.last_name

class PasswordChangeForm(forms.Form):
    current_password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control'}))
    new_password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control'}))
    confirm_password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control'}))
    
    def clean(self):
        cleaned_data = super().clean()
        new_password = cleaned_data.get('new_password')
        confirm_password = cleaned_data.get('confirm_password')
        
        if new_password and confirm_password and new_password != confirm_password:
            raise ValidationError('New passwords do not match.')
        
        return cleaned_data

class ForgotPasswordForm(forms.Form):
    email = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Enter your email'}))
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if not User.objects.filter(email=email).exists():
            raise ValidationError('No account found with this email.')
        return email

class VerificationCodeForm(forms.Form):
    code = forms.CharField(max_length=6, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter verification code'}))
    
    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
    
    def clean_code(self):
        code = self.cleaned_data.get('code')
        if self.user and str(self.user.code) != code:
            raise ValidationError('Invalid verification code.')
        return code
