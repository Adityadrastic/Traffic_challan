from django.urls import path
from . import views

urlpatterns = [
    path('tickets/', views.fine_tickets, name='fine_tickets'),
    path('add-new-fine/', views.add_new_fine, name='add_new_fine'),
    path('driver-past-fine/', views.driver_past_fine, name='driver_past_fine'),
    path('check-revenue-license/', views.check_revenue_license, name='check_revenue_license'),
    path('view-reported-fine/', views.view_reported_fine, name='view_reported_fine'),
    path('pending-fines/', views.pending_fines, name='pending_fines'),
    path('paid-fines/', views.paid_fines, name='paid_fines'),
    path('admin/tickets/', views.admin_fine_tickets, name='admin_fine_tickets'),
    path('admin/add-ticket/', views.add_fine_ticket, name='add_fine_ticket'),
    path('admin/edit-ticket/<str:fine_id>/', views.edit_fine_ticket, name='edit_fine_ticket'),
    path('admin/delete-ticket/<str:fine_id>/', views.delete_fine_ticket, name='delete_fine_ticket'),
    path('admin/pending-fines/', views.admin_pending_fines, name='admin_pending_fines'),
    path('admin/paid-fines/', views.admin_paid_fines, name='admin_paid_fines'),
    path('admin/mark-paid/<int:fine_id>/', views.mark_fine_paid, name='mark_fine_paid'),
    path('admin/delete-fine/<int:fine_id>/', views.delete_fine, name='delete_fine'),
    path('admin/edit-fine/<int:fine_id>/', views.edit_fine, name='edit_fine'),
    path('admin/statistics/', views.fine_statistics, name='fine_statistics'),
    path('api/get-fine-amount/', views.get_fine_amount, name='get_fine_amount'),
    path('api/search-drivers/', views.search_drivers, name='search_drivers'),
]
