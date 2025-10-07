from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone
import uuid

class User(AbstractUser):
    USER_TYPE_CHOICES = [
        ('admin', 'Traffic Police Admin'),
        ('tpo', 'Traffic Police Officer'),
        ('driver', 'Vehicle Driver'),
        ('mtd', 'Motor Traffic Department'),
    ]
    
    user_type = models.CharField(max_length=10, choices=USER_TYPE_CHOICES)
    email = models.EmailField(unique=True)
    code = models.IntegerField(default=0)
    status = models.CharField(max_length=20, default='pending')
    registered_at = models.DateField(default=timezone.now)
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'user_type']

class Admin(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='admin_profile')
    admin_name = models.CharField(max_length=255)
    
    def __str__(self):
        return self.admin_name

class TPO(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='tpo_profile')
    police_id = models.CharField(max_length=255, unique=True)
    officer_name = models.CharField(max_length=255)
    police_station = models.CharField(max_length=255)
    court = models.CharField(max_length=255)
    
    def __str__(self):
        return f"{self.officer_name} ({self.police_id})"

class Driver(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='driver_profile')
    license_id = models.CharField(max_length=255, unique=True)
    driver_name = models.CharField(max_length=255)
    home_address = models.CharField(max_length=255)
    license_issue_date = models.DateField()
    license_expire_date = models.DateField()
    class_of_vehicle = models.CharField(max_length=255)
    
    def __str__(self):
        return f"{self.driver_name} ({self.license_id})"

class MTD(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='mtd_profile')
    
    def __str__(self):
        return f"MTD User {self.user.id}"

class RevenueLicense(models.Model):
    vehicle_no = models.CharField(max_length=255, primary_key=True)
    reference_no = models.CharField(max_length=255, unique=True)
    vehicle_type = models.CharField(max_length=255)
    fuel_type = models.CharField(max_length=255)
    owner_name = models.CharField(max_length=255)
    owner_address = models.CharField(max_length=255)
    issue_date = models.DateField()
    expire_date = models.DateField()
    
    def __str__(self):
        return f"{self.vehicle_no} - {self.owner_name}"
