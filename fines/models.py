from django.db import models
from accounts.models import TPO, Driver
from django.utils import timezone

class FineTicket(models.Model):
    fine_id = models.CharField(max_length=255, primary_key=True)
    section_of_act = models.CharField(max_length=255)
    provision = models.CharField(max_length=255)
    fine_amount = models.DecimalField(max_digits=10, decimal_places=2)
    
    def __str__(self):
        return f"{self.fine_id} - {self.section_of_act}"

class IssuedFine(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('paid', 'Paid'),
    ]
    
    ref_no = models.AutoField(primary_key=True)
    police_id = models.ForeignKey(TPO, on_delete=models.CASCADE, to_field='police_id')
    license_id = models.ForeignKey(Driver, on_delete=models.CASCADE, to_field='license_id')
    vehicle_no = models.CharField(max_length=255)
    class_of_vehicle = models.CharField(max_length=255)
    place = models.CharField(max_length=255)
    issued_date = models.DateField(default=timezone.now)
    issued_time = models.TimeField(default=timezone.now)
    expire_date = models.DateField()
    court = models.CharField(max_length=255)
    court_date = models.DateField()
    provisions = models.CharField(max_length=255)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    paid_date = models.DateField(null=True, blank=True)
    
    def __str__(self):
        return f"Fine {self.ref_no} - {self.license_id.driver_name}"
    
    class Meta:
        ordering = ['-issued_date']
