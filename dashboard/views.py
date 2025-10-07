from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count, Sum, Q
from django.utils import timezone
from datetime import date, timedelta
from accounts.models import User, Driver, TPO, Admin, MTD, RevenueLicense
from fines.models import IssuedFine, FineTicket

@login_required
def admin_dashboard(request):
    """Admin dashboard view"""
    if request.user.user_type != 'admin':
        messages.error(request, 'Access denied. Admin users only.')
        return redirect('home')
    
    # Get statistics
    total_drivers = Driver.objects.count()
    total_tpos = TPO.objects.count()
    total_fines = IssuedFine.objects.count()
    pending_fines = IssuedFine.objects.filter(status='pending').count()
    paid_fines = IssuedFine.objects.filter(status='paid').count()
    
    # Revenue statistics
    total_revenue = IssuedFine.objects.filter(status='paid').aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    pending_revenue = IssuedFine.objects.filter(status='pending').aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    
    # Recent activities
    recent_fines = IssuedFine.objects.all().order_by('-issued_date')[:5]
    recent_drivers = Driver.objects.all().order_by('-user__registered_at')[:5]
    
    # Monthly statistics
    current_month = timezone.now().month
    current_year = timezone.now().year
    
    monthly_fines = IssuedFine.objects.filter(
        issued_date__month=current_month,
        issued_date__year=current_year
    ).count()
    
    monthly_revenue = IssuedFine.objects.filter(
        issued_date__month=current_month,
        issued_date__year=current_year,
        status='paid'
    ).aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    
    context = {
        'total_drivers': total_drivers,
        'total_tpos': total_tpos,
        'total_fines': total_fines,
        'pending_fines': pending_fines,
        'paid_fines': paid_fines,
        'total_revenue': total_revenue,
        'pending_revenue': pending_revenue,
        'monthly_fines': monthly_fines,
        'monthly_revenue': monthly_revenue,
        'recent_fines': recent_fines,
        'recent_drivers': recent_drivers,
    }
    
    return render(request, 'dashboard/admin_dashboard.html', context)

@login_required
def tpo_dashboard(request):
    """TPO dashboard view"""
    if request.user.user_type != 'tpo':
        messages.error(request, 'Access denied. TPO users only.')
        return redirect('home')
    
    tpo = request.user.tpo_profile
    
    # Get TPO-specific statistics
    total_fines_issued = IssuedFine.objects.filter(police_id=tpo).count()
    pending_fines_issued = IssuedFine.objects.filter(police_id=tpo, status='pending').count()
    paid_fines_issued = IssuedFine.objects.filter(police_id=tpo, status='paid').count()
    
    # Recent fines issued by this TPO
    recent_fines = IssuedFine.objects.filter(police_id=tpo).order_by('-issued_date')[:5]
    
    # Today's fines
    today = date.today()
    today_fines = IssuedFine.objects.filter(
        police_id=tpo,
        issued_date=today
    ).count()
    
    context = {
        'tpo': tpo,
        'total_fines_issued': total_fines_issued,
        'pending_fines_issued': pending_fines_issued,
        'paid_fines_issued': paid_fines_issued,
        'today_fines': today_fines,
        'recent_fines': recent_fines,
    }
    
    return render(request, 'dashboard/tpo_dashboard.html', context)

@login_required
def driver_dashboard(request):
    """Driver dashboard view"""
    if request.user.user_type != 'driver':
        messages.error(request, 'Access denied. Driver users only.')
        return redirect('home')
    
    driver = request.user.driver_profile
    
    # Get driver-specific statistics
    total_fines = IssuedFine.objects.filter(license_id=driver).count()
    pending_fines = IssuedFine.objects.filter(license_id=driver, status='pending').count()
    paid_fines = IssuedFine.objects.filter(license_id=driver, status='paid').count()
    
    # Fine amounts
    total_amount = IssuedFine.objects.filter(license_id=driver).aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    pending_amount = IssuedFine.objects.filter(license_id=driver, status='pending').aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    paid_amount = IssuedFine.objects.filter(license_id=driver, status='paid').aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    
    # Recent fines
    recent_fines = IssuedFine.objects.filter(license_id=driver).order_by('-issued_date')[:5]
    
    # License expiry warning
    days_to_expiry = (driver.license_expire_date - date.today()).days
    license_warning = days_to_expiry <= 30
    
    context = {
        'driver': driver,
        'total_fines': total_fines,
        'pending_fines': pending_fines,
        'paid_fines': paid_fines,
        'total_amount': total_amount,
        'pending_amount': pending_amount,
        'paid_amount': paid_amount,
        'recent_fines': recent_fines,
        'days_to_expiry': days_to_expiry,
        'license_warning': license_warning,
    }
    
    return render(request, 'dashboard/driver_dashboard.html', context)

@login_required
def mtd_dashboard(request):
    """MTD dashboard view"""
    if request.user.user_type != 'mtd':
        messages.error(request, 'Access denied. MTD users only.')
        return redirect('home')
    
    # Get MTD-specific statistics
    total_drivers = Driver.objects.count()
    total_vehicles = RevenueLicense.objects.count()
    
    # Recent registrations
    recent_drivers = Driver.objects.all().order_by('-user__registered_at')[:5]
    recent_vehicles = RevenueLicense.objects.all().order_by('-issue_date')[:5]
    
    # Expiring licenses (within 30 days)
    thirty_days_from_now = date.today() + timedelta(days=30)
    expiring_licenses = Driver.objects.filter(license_expire_date__lte=thirty_days_from_now).count()
    
    # Expiring revenue licenses
    expiring_revenue = RevenueLicense.objects.filter(expire_date__lte=thirty_days_from_now).count()
    
    context = {
        'total_drivers': total_drivers,
        'total_vehicles': total_vehicles,
        'expiring_licenses': expiring_licenses,
        'expiring_revenue': expiring_revenue,
        'recent_drivers': recent_drivers,
        'recent_vehicles': recent_vehicles,
    }
    
    return render(request, 'dashboard/mtd_dashboard.html', context)

@login_required
def view_all_drivers(request):
    """View all drivers (Admin and MTD)"""
    if request.user.user_type not in ['admin', 'mtd']:
        messages.error(request, 'Access denied.')
        return redirect('home')
    
    drivers = Driver.objects.all().order_by('-user__registered_at')
    
    # Search functionality
    search_query = request.GET.get('search', '')
    if search_query:
        drivers = drivers.filter(
            Q(license_id__icontains=search_query) |
            Q(driver_name__icontains=search_query) |
            Q(home_address__icontains=search_query)
        )
    
    # Calculate dates for license status
    from datetime import date, timedelta
    today = date.today()
    warning_date = today + timedelta(days=30)
    
    # Pagination
    from django.core.paginator import Paginator
    paginator = Paginator(drivers, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Statistics
    total_drivers = drivers.count()
    active_licenses = drivers.filter(license_expire_date__gt=today).count()
    expiring_soon = drivers.filter(
        license_expire_date__lte=warning_date,
        license_expire_date__gt=today
    ).count()
    expired_licenses = drivers.filter(license_expire_date__lte=today).count()
    
    # Get fine statistics for each driver
    from fines.models import IssuedFine
    drivers_with_stats = []
    for driver in page_obj:
        total_fines = IssuedFine.objects.filter(license_id=driver).count()
        pending_fines = IssuedFine.objects.filter(license_id=driver, status='pending').count()
        paid_fines = IssuedFine.objects.filter(license_id=driver, status='paid').count()
        
        driver.total_fines = total_fines
        driver.pending_fines = pending_fines
        driver.paid_fines = paid_fines
        drivers_with_stats.append(driver)
    
    context = {
        'drivers': drivers_with_stats,
        'page_obj': page_obj,
        'is_paginated': page_obj.has_other_pages(),
        'search_query': search_query,
        'total_drivers': total_drivers,
        'active_licenses': active_licenses,
        'expiring_soon': expiring_soon,
        'expired_licenses': expired_licenses,
        'today': today,
        'warning_date': warning_date,
    }
    
    return render(request, 'dashboard/view_all_drivers.html', context)

@login_required
def view_all_tpos(request):
    """View all TPOs (Admin only)"""
    if request.user.user_type != 'admin':
        messages.error(request, 'Access denied. Admin users only.')
        return redirect('home')
    
    tpos = TPO.objects.all().order_by('-user__registered_at')
    
    # Search functionality
    search_query = request.GET.get('search', '')
    if search_query:
        tpos = tpos.filter(
            Q(police_id__icontains=search_query) |
            Q(officer_name__icontains=search_query) |
            Q(police_station__icontains=search_query)
        )
    
    # Pagination
    from django.core.paginator import Paginator
    paginator = Paginator(tpos, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Statistics
    total_tpos = tpos.count()
    active_tpos = tpos.filter(user__status='verified').count()
    pending_tpos = tpos.filter(user__status='pending').count()
    
    # Get fine statistics for each TPO
    from fines.models import IssuedFine
    tpos_with_stats = []
    for tpo in page_obj:
        total_fines = IssuedFine.objects.filter(police_id=tpo).count()
        pending_fines = IssuedFine.objects.filter(police_id=tpo, status='pending').count()
        paid_fines = IssuedFine.objects.filter(police_id=tpo, status='paid').count()
        
        tpo.total_fines = total_fines
        tpo.pending_fines = pending_fines
        tpo.paid_fines = paid_fines
        tpos_with_stats.append(tpo)
    
    context = {
        'tpos': tpos_with_stats,
        'page_obj': page_obj,
        'is_paginated': page_obj.has_other_pages(),
        'search_query': search_query,
        'total_tpos': total_tpos,
        'active_tpos': active_tpos,
        'pending_tpos': pending_tpos,
    }
    
    return render(request, 'dashboard/view_all_tpos.html', context)

@login_required
def add_traffic_officer(request):
    """Add traffic officer (Admin only)"""
    if request.user.user_type != 'admin':
        messages.error(request, 'Access denied. Admin users only.')
        return redirect('home')
    
    from accounts.forms import TPORegistrationForm, UserRegistrationForm
    
    if request.method == 'POST':
        tpo_form = TPORegistrationForm(request.POST)
        if tpo_form.is_valid():
            police_id = tpo_form.cleaned_data['police_id']
            email = f"{police_id}@stfms.com"
            
            # Check if user with this email already exists
            if User.objects.filter(email=email).exists():
                messages.error(request, f'A user with email {email} already exists. Please use a different police ID.')
                return render(request, 'dashboard/add_traffic_officer.html', {'form': tpo_form})
            
            # Create user first
            user = User.objects.create_user(
                username=police_id,
                email=email,
                password='password123',  # Default password
                user_type='tpo',
                status='verified'
            )
            
            # Create TPO profile
            tpo = tpo_form.save(commit=False)
            tpo.user = user
            tpo.save()
            
            messages.success(request, f'Traffic Officer {tpo.officer_name} added successfully! Default password: password123')
            return redirect('view_all_tpos')
    else:
        tpo_form = TPORegistrationForm()
    
    return render(request, 'dashboard/add_traffic_officer.html', {'form': tpo_form})

@login_required
def add_driver(request):
    """Add driver (MTD and Admin users)"""
    if request.user.user_type not in ['mtd', 'admin']:
        messages.error(request, 'Access denied. MTD or Admin users only.')
        return redirect('home')
    
    from accounts.forms import DriverRegistrationForm
    
    if request.method == 'POST':
        driver_form = DriverRegistrationForm(request.POST)
        if driver_form.is_valid():
            license_id = driver_form.cleaned_data['license_id']
            email = f"{license_id}@stfms.com"
            
            # Check if user with this email already exists
            if User.objects.filter(email=email).exists():
                messages.error(request, f'A user with email {email} already exists. Please use a different license ID.')
                return render(request, 'dashboard/add_driver.html', {
                    'form': driver_form, 
                    'dashboard_url': 'admin_dashboard' if request.user.user_type == 'admin' else 'mtd_dashboard'
                })
            
            # Create user first
            user = User.objects.create_user(
                username=license_id,
                email=email,
                password='password123',  # Default password
                user_type='driver',
                status='verified'
            )
            
            # Create driver profile
            driver = driver_form.save(commit=False)
            driver.user = user
            driver.save()
            
            messages.success(request, f'Driver {driver.driver_name} added successfully! Default password: password123')
            return redirect('view_all_drivers')
    else:
        driver_form = DriverRegistrationForm()
    
    # Determine the correct dashboard to redirect to
    dashboard_url = 'admin_dashboard' if request.user.user_type == 'admin' else 'mtd_dashboard'
    
    return render(request, 'dashboard/add_driver.html', {
        'form': driver_form, 
        'dashboard_url': dashboard_url
    })

@login_required
def edit_driver(request, license_id):
    """Edit driver (MTD only)"""
    if request.user.user_type != 'mtd':
        messages.error(request, 'Access denied. MTD users only.')
        return redirect('home')
    
    driver = get_object_or_404(Driver, license_id=license_id)
    
    if request.method == 'POST':
        from accounts.forms import DriverRegistrationForm
        form = DriverRegistrationForm(request.POST, instance=driver)
        if form.is_valid():
            form.save()
            messages.success(request, f'Driver {driver.driver_name} updated successfully!')
            return redirect('view_all_drivers')
    else:
        from accounts.forms import DriverRegistrationForm
        form = DriverRegistrationForm(instance=driver)
    
    return render(request, 'dashboard/edit_driver.html', {'form': form, 'driver': driver})

@login_required
def delete_driver(request, license_id):
    """Delete driver (MTD only)"""
    if request.user.user_type != 'mtd':
        messages.error(request, 'Access denied. MTD users only.')
        return redirect('home')
    
    if request.method == 'POST':
        driver = get_object_or_404(Driver, license_id=license_id)
        driver_name = driver.driver_name
        driver.user.delete()  # This will also delete the driver profile
        messages.success(request, f'Driver {driver_name} deleted successfully!')
        return redirect('view_all_drivers')
    
    return redirect('view_all_drivers')

@login_required
def edit_tpo(request, police_id):
    """Edit TPO (Admin only)"""
    if request.user.user_type != 'admin':
        messages.error(request, 'Access denied. Admin users only.')
        return redirect('home')
    
    tpo = get_object_or_404(TPO, police_id=police_id)
    
    if request.method == 'POST':
        from accounts.forms import TPORegistrationForm
        form = TPORegistrationForm(request.POST, instance=tpo)
        if form.is_valid():
            form.save()
            messages.success(request, f'Traffic Officer {tpo.officer_name} updated successfully!')
            return redirect('view_all_tpos')
    else:
        from accounts.forms import TPORegistrationForm
        form = TPORegistrationForm(instance=tpo)
    
    return render(request, 'dashboard/edit_tpo.html', {'form': form, 'tpo': tpo})

@login_required
def delete_tpo(request, police_id):
    """Delete TPO (Admin only)"""
    if request.user.user_type != 'admin':
        messages.error(request, 'Access denied. Admin users only.')
        return redirect('home')
    
    if request.method == 'POST':
        tpo = get_object_or_404(TPO, police_id=police_id)
        officer_name = tpo.officer_name
        tpo.user.delete()  # This will also delete the TPO profile
        messages.success(request, f'Traffic Officer {officer_name} deleted successfully!')
        return redirect('view_all_tpos')
    
    return redirect('view_all_tpos')
