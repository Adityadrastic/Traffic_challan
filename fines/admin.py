from django.contrib import admin
from .models import FineTicket, IssuedFine

class FineTicketAdmin(admin.ModelAdmin):
    list_display = ('fine_id', 'section_of_act', 'provision', 'fine_amount')
    search_fields = ('fine_id', 'section_of_act', 'provision')
    ordering = ('fine_id',)

class IssuedFineAdmin(admin.ModelAdmin):
    list_display = ('ref_no', 'police_id', 'license_id', 'vehicle_no', 'place', 'issued_date', 'status', 'total_amount')
    list_filter = ('status', 'issued_date', 'police_id__police_station', 'court')
    search_fields = ('ref_no', 'police_id__police_id', 'license_id__license_id', 'vehicle_no')
    readonly_fields = ('ref_no', 'issued_date', 'issued_time')
    ordering = ('-issued_date',)
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('ref_no', 'police_id', 'license_id', 'vehicle_no', 'class_of_vehicle')
        }),
        ('Violation Details', {
            'fields': ('place', 'provisions', 'total_amount')
        }),
        ('Court Information', {
            'fields': ('court', 'court_date', 'expire_date')
        }),
        ('Status', {
            'fields': ('status', 'paid_date')
        }),
        ('Timestamps', {
            'fields': ('issued_date', 'issued_time'),
            'classes': ('collapse',)
        }),
    )

admin.site.register(FineTicket, FineTicketAdmin)
admin.site.register(IssuedFine, IssuedFineAdmin)
