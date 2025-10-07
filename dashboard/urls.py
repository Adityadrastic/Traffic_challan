from django.urls import path
from . import views

urlpatterns = [
    path('admin/', views.admin_dashboard, name='admin_dashboard'),
    path('tpo/', views.tpo_dashboard, name='tpo_dashboard'),
    path('driver/', views.driver_dashboard, name='driver_dashboard'),
    path('mtd/', views.mtd_dashboard, name='mtd_dashboard'),
    path('drivers/', views.view_all_drivers, name='view_all_drivers'),
    path('tpos/', views.view_all_tpos, name='view_all_tpos'),
    path('add-tpo/', views.add_traffic_officer, name='add_traffic_officer'),
    path('add-driver/', views.add_driver, name='add_driver'),
    path('edit-driver/<str:license_id>/', views.edit_driver, name='edit_driver'),
    path('delete-driver/<str:license_id>/', views.delete_driver, name='delete_driver'),
    path('edit-tpo/<str:police_id>/', views.edit_tpo, name='edit_tpo'),
    path('delete-tpo/<str:police_id>/', views.delete_tpo, name='delete_tpo'),
]
