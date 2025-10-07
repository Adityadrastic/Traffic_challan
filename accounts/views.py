from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import Group
from django.db import transaction
from django.utils import timezone
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import random
import hashlib
from .forms import (
    UserRegistrationForm, AdminRegistrationForm, TPORegistrationForm,
    DriverRegistrationForm, RevenueLicenseForm, UserLoginForm,
    ProfileUpdateForm, PasswordChangeForm, ForgotPasswordForm, VerificationCodeForm
)
from .models import User, Admin, TPO, Driver, MTD, RevenueLicense

def generate_verification_code():
    """Generate a 6-digit verification code"""
    return random.randint(100000, 999999)

def hash_password(password):
    """Hash password using MD5 (keeping compatibility with existing system)"""
    return hashlib.md5(password.encode()).hexdigest()

def home(request):
    """Home page view"""
    return render(request, 'home.html')

def user_login(request):
    """User login view"""
    if request.method == 'POST':
        form = UserLoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.get_full_name() or user.email}!')
                # Redirect based on user type
                if user.user_type == 'admin':
                    return redirect('admin_dashboard')
                elif user.user_type == 'tpo':
                    return redirect('tpo_dashboard')
                elif user.user_type == 'driver':
                    return redirect('driver_dashboard')
                elif user.user_type == 'mtd':
                    return redirect('mtd_dashboard')
            messages.error(request, 'Invalid email or password.')
    else:
        form = UserLoginForm()
    
    return render(request, 'accounts/login.html', {'form': form})

def user_logout(request):
    """User logout view"""
    logout(request)
    messages.success(request, 'You have been successfully logged out.')
    return redirect('home')

def register(request):
    """User registration view"""
    if request.method == 'POST':
        user_form = UserRegistrationForm(request.POST)
        
        if user_form.is_valid():
            user = user_form.save(commit=False)
            user.set_password(user_form.cleaned_data['password1'])
            user.code = generate_verification_code()
            user.status = 'pending'
            user.save()
            
            # Create profile based on user type
            user_type = user_form.cleaned_data['user_type']
            
            if user_type == 'admin':
                return redirect('admin_register', user_id=user.id)
            elif user_type == 'tpo':
                return redirect('tpo_register', user_id=user.id)
            elif user_type == 'driver':
                return redirect('driver_register', user_id=user.id)
            elif user_type == 'mtd':
                return redirect('mtd_register', user_id=user.id)
    else:
        user_form = UserRegistrationForm()
    
    return render(request, 'accounts/register.html', {'form': user_form})

def admin_register(request, user_id):
    """Admin profile registration view"""
    user = get_object_or_404(User, id=user_id, user_type='admin')
    
    if request.method == 'POST':
        form = AdminRegistrationForm(request.POST)
        if form.is_valid():
            admin = form.save(commit=False)
            admin.user = user
            admin.save()
            
            # Auto-verify admin for demo purposes
            user.status = 'verified'
            user.save()
            
            messages.success(request, 'Admin account created successfully! You can now login.')
            return redirect('user_login')
    else:
        form = AdminRegistrationForm()
    
    return render(request, 'accounts/admin_register.html', {'form': form, 'user': user})

def tpo_register(request, user_id):
    """TPO profile registration view"""
    user = get_object_or_404(User, id=user_id, user_type='tpo')
    
    if request.method == 'POST':
        form = TPORegistrationForm(request.POST)
        if form.is_valid():
            tpo = form.save(commit=False)
            tpo.user = user
            tpo.save()
            
            # Auto-verify TPO for demo purposes
            user.status = 'verified'
            user.save()
            
            messages.success(request, 'TPO account created successfully! You can now login.')
            return redirect('user_login')
    else:
        form = TPORegistrationForm()
    
    return render(request, 'accounts/tpo_register.html', {'form': form, 'user': user})

def driver_register(request, user_id):
    """Driver profile registration view"""
    user = get_object_or_404(User, id=user_id, user_type='driver')
    
    if request.method == 'POST':
        form = DriverRegistrationForm(request.POST)
        if form.is_valid():
            driver = form.save(commit=False)
            driver.user = user
            driver.save()
            
            # Auto-verify driver for demo purposes
            user.status = 'verified'
            user.save()
            
            messages.success(request, 'Driver account created successfully! You can now login.')
            return redirect('user_login')
    else:
        form = DriverRegistrationForm()
    
    return render(request, 'accounts/driver_register.html', {'form': form, 'user': user})

def mtd_register(request, user_id):
    """MTD profile registration view"""
    user = get_object_or_404(User, id=user_id, user_type='mtd')
    
    if request.method == 'POST':
        mtd = MTD(user=user)
        mtd.save()
        
        # Auto-verify MTD for demo purposes
        user.status = 'verified'
        user.save()
        
        messages.success(request, 'MTD account created successfully! You can now login.')
        return redirect('user_login')
    
    return render(request, 'accounts/mtd_register.html', {'user': user})

@login_required
def profile(request):
    """User profile view"""
    user = request.user
    
    if request.method == 'POST':
        form = ProfileUpdateForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile')
    else:
        form = ProfileUpdateForm(instance=user)
    
    context = {
        'user': user,
        'form': form,
    }
    
    # Add profile-specific data based on user type
    if user.user_type == 'admin' and hasattr(user, 'admin_profile'):
        context['profile'] = user.admin_profile
    elif user.user_type == 'tpo' and hasattr(user, 'tpo_profile'):
        context['profile'] = user.tpo_profile
    elif user.user_type == 'driver' and hasattr(user, 'driver_profile'):
        context['profile'] = user.driver_profile
    elif user.user_type == 'mtd' and hasattr(user, 'mtd_profile'):
        context['profile'] = user.mtd_profile
    
    return render(request, 'accounts/profile.html', context)

@login_required
def change_password(request):
    """Change password view"""
    if request.method == 'POST':
        form = PasswordChangeForm(request.POST)
        if form.is_valid():
            user = request.user
            current_password = form.cleaned_data['current_password']
            new_password = form.cleaned_data['new_password']
            
            if user.check_password(current_password):
                user.set_password(new_password)
                user.save()
                messages.success(request, 'Password changed successfully! Please login again.')
                return redirect('user_login')
            else:
                messages.error(request, 'Current password is incorrect.')
    else:
        form = PasswordChangeForm()
    
    return render(request, 'accounts/change_password.html', {'form': form})

def forgot_password(request):
    """Forgot password view"""
    if request.method == 'POST':
        form = ForgotPasswordForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            user = User.objects.get(email=email)
            
            # Generate new verification code
            user.code = generate_verification_code()
            user.save()
            
            # In a real application, send email with verification code
            messages.success(request, f'Verification code sent to {email}. For demo purposes, your code is: {user.code}')
            return redirect('verification_code', user_id=user.id)
    else:
        form = ForgotPasswordForm()
    
    return render(request, 'accounts/forgot_password.html', {'form': form})

def verification_code(request, user_id):
    """Verification code view"""
    user = get_object_or_404(User, id=user_id)
    
    if request.method == 'POST':
        form = VerificationCodeForm(request.POST, user=user)
        if form.is_valid():
            return redirect('new_password', user_id=user.id)
    else:
        form = VerificationCodeForm(user=user)
    
    return render(request, 'accounts/verification_code.html', {'form': form, 'user': user})

def new_password(request, user_id):
    """New password view"""
    user = get_object_or_404(User, id=user_id)
    
    if request.method == 'POST':
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        
        if password1 and password2 and password1 == password2:
            user.set_password(password1)
            user.save()
            messages.success(request, 'Password changed successfully! You can now login.')
            return redirect('user_login')
        else:
            messages.error(request, 'Passwords do not match.')
    
    return render(request, 'accounts/new_password.html', {'user': user})

@login_required
def add_revenue_license(request):
    """Add revenue license view (MTD only)"""
    if request.user.user_type != 'mtd':
        messages.error(request, 'Access denied. MTD users only.')
        return redirect('home')
    
    if request.method == 'POST':
        form = RevenueLicenseForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Revenue license added successfully!')
            return redirect('mtd_dashboard')
    else:
        form = RevenueLicenseForm()
    
    return render(request, 'accounts/add_revenue_license.html', {'form': form})

@login_required
def view_revenue_licenses(request):
    """View revenue licenses view (MTD only)"""
    if request.user.user_type != 'mtd':
        messages.error(request, 'Access denied. MTD users only.')
        return redirect('home')
    
    licenses = RevenueLicense.objects.all().order_by('-issue_date')
    return render(request, 'accounts/view_revenue_licenses.html', {'licenses': licenses})
