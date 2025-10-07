from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Q, Count, Sum
from django.utils import timezone
from django.core.paginator import Paginator
from datetime import date, timedelta
import json
from .models import FineTicket, IssuedFine
from accounts.models import Driver, TPO, RevenueLicense
from .forms import IssuedFineForm, FineTicketForm

@login_required
def fine_tickets(request):
    """View all fine tickets/provisions"""
    tickets = FineTicket.objects.all().order_by('fine_id')
    return render(request, 'fines/fine_tickets.html', {'tickets': tickets})

@login_required
def add_new_fine(request):
    """Add new fine (TPO only)"""
    if request.user.user_type != 'tpo':
        messages.error(request, 'Access denied. TPO users only.')
        return redirect('home')
    
    if request.method == 'POST':
        form = IssuedFineForm(request.POST)
        if form.is_valid():
            fine = form.save(commit=False)
            fine.police_id = request.user.tpo_profile
            fine.issued_date = date.today()
            fine.issued_time = timezone.now().time()
            fine.expire_date = date.today() + timedelta(days=21)  # 21 days to pay
            fine.court_date = fine.expire_date
            fine.save()
            
            messages.success(request, f'Fine issued successfully! Reference: {fine.ref_no}')
            return redirect('tpo_dashboard')
    else:
        form = IssuedFineForm()
    
    return render(request, 'fines/add_new_fine.html', {'form': form})

@login_required
def driver_past_fine(request):
    """View driver's past fines (TPO only)"""
    if request.user.user_type != 'tpo':
        messages.error(request, 'Access denied. TPO users only.')
        return redirect('home')
    
    if request.method == 'POST':
        license_id = request.POST.get('license_id')
        if license_id:
            try:
                driver = Driver.objects.get(license_id=license_id)
                fines = IssuedFine.objects.filter(license_id=driver).order_by('-issued_date')
                return render(request, 'fines/driver_past_fine.html', {
                    'driver': driver,
                    'fines': fines,
                    'searched': True
                })
            except Driver.DoesNotExist:
                messages.error(request, 'Driver not found with this license ID.')
    
    return render(request, 'fines/driver_past_fine.html', {'searched': False})

@login_required
def check_revenue_license(request):
    """Check revenue license (TPO only)"""
    if request.user.user_type != 'tpo':
        messages.error(request, 'Access denied. TPO users only.')
        return redirect('home')
    
    if request.method == 'POST':
        vehicle_no = request.POST.get('vehicle_no')
        if vehicle_no:
            try:
                license = RevenueLicense.objects.get(vehicle_no=vehicle_no)
                return render(request, 'fines/check_revenue_license.html', {
                    'license': license,
                    'searched': True
                })
            except RevenueLicense.DoesNotExist:
                messages.error(request, 'Revenue license not found for this vehicle.')
    
    return render(request, 'fines/check_revenue_license.html', {'searched': False})

@login_required
def view_reported_fine(request):
    """View reported fines (TPO only)"""
    if request.user.user_type != 'tpo':
        messages.error(request, 'Access denied. TPO users only.')
        return redirect('home')
    
    tpo = request.user.tpo_profile
    fines = IssuedFine.objects.filter(police_id=tpo).order_by('-issued_date')
    
    # Pagination
    paginator = Paginator(fines, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'fines/view_reported_fine.html', {
        'page_obj': page_obj,
        'fines': page_obj,  # For template compatibility
        'total_fines': fines.count()
    })

@login_required
def pending_fines(request):
    """View pending fines (Driver only)"""
    if request.user.user_type != 'driver':
        messages.error(request, 'Access denied. Driver users only.')
        return redirect('home')
    
    driver = request.user.driver_profile
    pending_fines = IssuedFine.objects.filter(
        license_id=driver,
        status='pending'
    ).order_by('-issued_date')
    
    return render(request, 'fines/pending_fines.html', {'fines': pending_fines})

@login_required
def paid_fines(request):
    """View paid fines (Driver only)"""
    if request.user.user_type != 'driver':
        messages.error(request, 'Access denied. Driver users only.')
        return redirect('home')
    
    driver = request.user.driver_profile
    paid_fines = IssuedFine.objects.filter(
        license_id=driver,
        status='paid'
    ).order_by('-paid_date')
    
    return render(request, 'fines/paid_fines.html', {'fines': paid_fines})

@login_required
def admin_fine_tickets(request):
    """Manage fine tickets (Admin only)"""
    if request.user.user_type != 'admin':
        messages.error(request, 'Access denied. Admin users only.')
        return redirect('home')
    
    tickets = FineTicket.objects.all().order_by('fine_id')
    return render(request, 'fines/admin_fine_tickets.html', {'tickets': tickets})

@login_required
def add_fine_ticket(request):
    """Add new fine ticket (Admin only)"""
    if request.user.user_type != 'admin':
        messages.error(request, 'Access denied. Admin users only.')
        return redirect('home')
    
    if request.method == 'POST':
        form = FineTicketForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, f'Fine ticket {form.cleaned_data["fine_id"]} added successfully!')
            return redirect('admin_fine_tickets')
    else:
        form = FineTicketForm()
    
    return render(request, 'fines/add_fine_ticket.html', {'form': form})

@login_required
def edit_fine_ticket(request, fine_id):
    """Edit fine ticket (Admin only)"""
    if request.user.user_type != 'admin':
        messages.error(request, 'Access denied. Admin users only.')
        return redirect('home')
    
    ticket = get_object_or_404(FineTicket, fine_id=fine_id)
    
    if request.method == 'POST':
        section_of_act = request.POST.get('section_of_act')
        provision = request.POST.get('provision')
        fine_amount = request.POST.get('fine_amount')
        
        if section_of_act and provision and fine_amount:
            ticket.section_of_act = section_of_act
            ticket.provision = provision
            ticket.fine_amount = float(fine_amount)
            ticket.save()
            
            messages.success(request, f'Fine ticket {fine_id} updated successfully!')
        else:
            messages.error(request, 'All fields are required.')
    
    return redirect('admin_fine_tickets')

@login_required
def delete_fine_ticket(request, fine_id):
    """Delete fine ticket (Admin only)"""
    if request.user.user_type != 'admin':
        messages.error(request, 'Access denied. Admin users only.')
        return redirect('home')
    
    if request.method == 'POST':
        ticket = get_object_or_404(FineTicket, fine_id=fine_id)
        ticket.delete()
        messages.success(request, f'Fine ticket {fine_id} deleted successfully!')
    
    return redirect('admin_fine_tickets')

@login_required
def admin_pending_fines(request):
    """View pending fines (Admin only)"""
    if request.user.user_type != 'admin':
        messages.error(request, 'Access denied. Admin users only.')
        return redirect('home')
    
    pending_fines = IssuedFine.objects.filter(status='pending').order_by('-issued_date')
    
    # Pagination
    paginator = Paginator(pending_fines, 15)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'fines/admin_pending_fines.html', {
        'page_obj': page_obj,
        'fines': page_obj,  # For template compatibility
        'total_pending': pending_fines.count()
    })

@login_required
def admin_paid_fines(request):
    """View paid fines (Admin only)"""
    if request.user.user_type != 'admin':
        messages.error(request, 'Access denied. Admin users only.')
        return redirect('home')
    
    paid_fines = IssuedFine.objects.filter(status='paid').order_by('-paid_date')
    
    # Pagination
    paginator = Paginator(paid_fines, 15)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'fines/admin_paid_fines.html', {
        'page_obj': page_obj,
        'fines': page_obj,  # For template compatibility
        'total_paid': paid_fines.count()
    })

@login_required
def mark_fine_paid(request, fine_id):
    """Mark fine as paid (Admin only)"""
    if request.user.user_type != 'admin':
        messages.error(request, 'Access denied. Admin users only.')
        return redirect('home')
    
    if request.method == 'POST':
        fine = get_object_or_404(IssuedFine, ref_no=fine_id)
        fine.status = 'paid'
        fine.paid_date = date.today()
        fine.save()
        
        messages.success(request, f'Fine {fine.ref_no} marked as paid successfully!')
        return redirect('admin_pending_fines')
    
    return redirect('admin_pending_fines')

@login_required
def delete_fine(request, fine_id):
    """Delete fine (Admin only)"""
    if request.user.user_type != 'admin':
        messages.error(request, 'Access denied. Admin users only.')
        return redirect('home')
    
    if request.method == 'POST':
        fine = get_object_or_404(IssuedFine, ref_no=fine_id)
        fine.delete()
        
        messages.success(request, f'Fine {fine_id} deleted successfully!')
        return redirect('admin_pending_fines')
    
    return redirect('admin_pending_fines')

@login_required
def edit_fine(request, fine_id):
    """Edit fine (Admin only)"""
    if request.user.user_type != 'admin':
        messages.error(request, 'Access denied. Admin users only.')
        return redirect('home')
    
    fine = get_object_or_404(IssuedFine, ref_no=fine_id)
    
    if request.method == 'POST':
        form = IssuedFineForm(request.POST, instance=fine)
        if form.is_valid():
            form.save()
            messages.success(request, f'Fine {fine.ref_no} updated successfully!')
            return redirect('admin_pending_fines')
    else:
        form = IssuedFineForm(instance=fine)
    
    return render(request, 'fines/edit_fine.html', {'form': form, 'fine': fine})

@login_required
def fine_statistics(request):
    """Fine statistics (Admin only)"""
    if request.user.user_type != 'admin':
        messages.error(request, 'Access denied. Admin users only.')
        return redirect('home')
    
    # Get statistics
    total_fines = IssuedFine.objects.count()
    pending_fines = IssuedFine.objects.filter(status='pending').count()
    paid_fines = IssuedFine.objects.filter(status='paid').count()
    total_amount = IssuedFine.objects.aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    paid_amount = IssuedFine.objects.filter(status='paid').aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    
    # Monthly statistics
    current_month = timezone.now().month
    current_year = timezone.now().year
    
    monthly_fines = IssuedFine.objects.filter(
        issued_date__month=current_month,
        issued_date__year=current_year
    ).count()
    
    monthly_amount = IssuedFine.objects.filter(
        issued_date__month=current_month,
        issued_date__year=current_year
    ).aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    
    context = {
        'total_fines': total_fines,
        'pending_fines': pending_fines,
        'paid_fines': paid_fines,
        'total_amount': total_amount,
        'paid_amount': paid_amount,
        'monthly_fines': monthly_fines,
        'monthly_amount': monthly_amount,
    }
    
    return render(request, 'fines/fine_statistics.html', context)

# API views for AJAX requests
@login_required
def get_fine_amount(request):
    """Get fine amount for a provision (AJAX)"""
    if request.method == 'POST':
        provision = request.POST.get('provision')
        try:
            ticket = FineTicket.objects.get(fine_id=provision)
            return JsonResponse({'amount': float(ticket.fine_amount)})
        except FineTicket.DoesNotExist:
            return JsonResponse({'error': 'Provision not found'}, status=404)
    
    return JsonResponse({'error': 'Invalid request'}, status=400)

@login_required
def search_drivers(request):
    """Search drivers (AJAX)"""
    if request.method == 'POST':
        query = request.POST.get('query', '')
        if query:
            drivers = Driver.objects.filter(
                Q(license_id__icontains=query) |
                Q(driver_name__icontains=query)
            )[:10]
            
            results = []
            for driver in drivers:
                results.append({
                    'license_id': driver.license_id,
                    'driver_name': driver.driver_name,
                    'home_address': driver.home_address,
                    'class_of_vehicle': driver.class_of_vehicle
                })
            
            return JsonResponse({'drivers': results})
    
    return JsonResponse({'error': 'Invalid request'}, status=400)
