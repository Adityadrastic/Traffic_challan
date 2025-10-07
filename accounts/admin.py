from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Admin, TPO, Driver, MTD, RevenueLicense

class CustomUserAdmin(UserAdmin):
    list_display = ('email', 'username', 'user_type', 'status', 'is_active', 'date_joined')
    list_filter = ('user_type', 'status', 'is_active', 'date_joined')
    search_fields = ('email', 'username')
    ordering = ('-date_joined',)
    
    fieldsets = (
        (None, {'fields': ('email', 'username', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'user_type')}),
        ('Status', {'fields': ('status', 'code', 'registered_at')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )
    
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'username', 'user_type', 'password1', 'password2'),
        }),
    )

class AdminProfileAdmin(admin.ModelAdmin):
    list_display = ('admin_name', 'user', 'user_email')
    search_fields = ('admin_name', 'user__email')
    
    def user_email(self, obj):
        return obj.user.email
    user_email.short_description = 'Email'

class TPOAdmin(admin.ModelAdmin):
    list_display = ('police_id', 'officer_name', 'police_station', 'court', 'user_email', 'status')
    list_filter = ('police_station', 'court', 'user__status')
    search_fields = ('police_id', 'officer_name', 'police_station')
    
    def user_email(self, obj):
        return obj.user.email
    user_email.short_description = 'Email'
    
    def status(self, obj):
        return obj.user.status
    status.short_description = 'Status'

class DriverAdmin(admin.ModelAdmin):
    list_display = ('license_id', 'driver_name', 'home_address', 'license_expire_date', 'user_email', 'status')
    list_filter = ('class_of_vehicle', 'license_expire_date', 'user__status')
    search_fields = ('license_id', 'driver_name', 'home_address')
    
    def user_email(self, obj):
        return obj.user.email
    user_email.short_description = 'Email'
    
    def status(self, obj):
        return obj.user.status
    status.short_description = 'Status'

class MTDAdmin(admin.ModelAdmin):
    list_display = ('id', 'user_email', 'status')
    
    def user_email(self, obj):
        return obj.user.email
    user_email.short_description = 'Email'
    
    def status(self, obj):
        return obj.user.status
    status.short_description = 'Status'

class RevenueLicenseAdmin(admin.ModelAdmin):
    list_display = ('vehicle_no', 'reference_no', 'vehicle_type', 'owner_name', 'issue_date', 'expire_date')
    list_filter = ('vehicle_type', 'fuel_type', 'issue_date', 'expire_date')
    search_fields = ('vehicle_no', 'reference_no', 'owner_name')
    ordering = ('-issue_date',)

# Register models
admin.site.register(User, CustomUserAdmin)
admin.site.register(Admin, AdminProfileAdmin)
admin.site.register(TPO, TPOAdmin)
admin.site.register(Driver, DriverAdmin)
admin.site.register(MTD, MTDAdmin)
admin.site.register(RevenueLicense, RevenueLicenseAdmin)
