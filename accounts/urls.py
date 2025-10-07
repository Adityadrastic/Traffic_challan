from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.user_login, name='user_login'),
    path('logout/', views.user_logout, name='user_logout'),
    path('register/', views.register, name='register'),
    path('admin/register/<int:user_id>/', views.admin_register, name='admin_register'),
    path('tpo/register/<int:user_id>/', views.tpo_register, name='tpo_register'),
    path('driver/register/<int:user_id>/', views.driver_register, name='driver_register'),
    path('mtd/register/<int:user_id>/', views.mtd_register, name='mtd_register'),
    path('profile/', views.profile, name='profile'),
    path('change-password/', views.change_password, name='change_password'),
    path('forgot-password/', views.forgot_password, name='forgot_password'),
    path('verification-code/<int:user_id>/', views.verification_code, name='verification_code'),
    path('new-password/<int:user_id>/', views.new_password, name='new_password'),
    path('add-revenue-license/', views.add_revenue_license, name='add_revenue_license'),
    path('view-revenue-licenses/', views.view_revenue_licenses, name='view_revenue_licenses'),
]
