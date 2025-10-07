from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from accounts.models import Admin, TPO, Driver, MTD, RevenueLicense
from fines.models import FineTicket
from datetime import date

User = get_user_model()

class Command(BaseCommand):
    help = 'Populate the database with initial data'

    def handle(self, *args, **options):
        self.stdout.write('Starting database population...')
        
        # Create fine tickets
        self.stdout.write('Creating fine tickets...')
        fine_tickets_data = [
            {
                'fine_id': '100',
                'section_of_act': 'Section 32',
                'provision': 'Revenue License to be displayed on motor vehicles and produced when required.',
                'fine_amount': 1500.00
            },
            {
                'fine_id': '102',
                'section_of_act': 'Section 128B',
                'provision': 'Driving a special purpose vehicle without obtaining a licence.',
                'fine_amount': 1000.00
            },
            {
                'fine_id': '103',
                'section_of_act': 'Section 128A',
                'provision': 'Failure to obtain authorization to drive a vehicle loaded with chemicals, hazardous waste, etc.',
                'fine_amount': 2000.00
            },
            {
                'fine_id': '104',
                'section_of_act': 'Section 130',
                'provision': 'Failure to have a Licence to drive a specific class of vehicles.',
                'fine_amount': 1000.00
            },
            {
                'fine_id': '105',
                'section_of_act': 'Section 135',
                'provision': 'Failure to carry a Driving Licence when driving.',
                'fine_amount': 2000.00
            },
            {
                'fine_id': '106',
                'section_of_act': 'Section 139A',
                'provision': 'Driving a special purpose vehicle without obtaining a licence',
                'fine_amount': 2000.00
            },
            {
                'fine_id': '107',
                'section_of_act': 'Section 148',
                'provision': 'Failure to comply with road rules.',
                'fine_amount': 2000.00
            },
            {
                'fine_id': '108',
                'section_of_act': 'Section 140 and 141',
                'provision': 'Not compliance with Speed limits provisions.',
                'fine_amount': 3000.00
            },
            {
                'fine_id': '109',
                'section_of_act': 'Section 155A',
                'provision': 'Excessive emission of smoke etc.',
                'fine_amount': 1000.00
            }
        ]
        
        for ticket_data in fine_tickets_data:
            FineTicket.objects.get_or_create(
                fine_id=ticket_data['fine_id'],
                defaults=ticket_data
            )
            self.stdout.write(f'Created fine ticket: {ticket_data["fine_id"]}')
        
        # Create sample admin user
        self.stdout.write('Creating admin user...')
        admin_user, created = User.objects.get_or_create(
            email='stfmssample@gmail.com',
            defaults={
                'username': 'admin',
                'user_type': 'admin',
                'status': 'verified',
                'code': 774073,
                'is_staff': True,
                'is_superuser': True
            }
        )
        if created:
            admin_user.set_password('password123')
            admin_user.save()
            self.stdout.write('Admin user created')
        else:
            self.stdout.write('Admin user already exists')
        
        # Create admin profile
        admin_profile, created = Admin.objects.get_or_create(
            user=admin_user,
            defaults={'admin_name': 'Traffic Police Admin'}
        )
        if created:
            self.stdout.write('Admin profile created')
        
        # Create sample TPO user
        self.stdout.write('Creating TPO user...')
        tpo_user, created = User.objects.get_or_create(
            email='P55555@stfms.com',
            defaults={
                'username': 'P55555',
                'user_type': 'tpo',
                'status': 'verified',
                'code': 0
            }
        )
        if created:
            tpo_user.set_password('password123')
            tpo_user.save()
            self.stdout.write('TPO user created')
        else:
            self.stdout.write('TPO user already exists')
        
        # Create TPO profile
        tpo_profile, created = TPO.objects.get_or_create(
            user=tpo_user,
            defaults={
                'police_id': 'P55555',
                'officer_name': 'H.R.S.Perera',
                'police_station': 'Mawanella',
                'court': 'Mawanella'
            }
        )
        if created:
            self.stdout.write('TPO profile created')
        
        # Create sample driver user
        self.stdout.write('Creating driver user...')
        driver_user, created = User.objects.get_or_create(
            email='B4500800@gmail.com',
            defaults={
                'username': 'B4500800',
                'user_type': 'driver',
                'status': 'verified',
                'code': 0
            }
        )
        if created:
            driver_user.set_password('password123')
            driver_user.save()
            self.stdout.write('Driver user created')
        else:
            self.stdout.write('Driver user already exists')
        
        # Create driver profile
        driver_profile, created = Driver.objects.get_or_create(
            user=driver_user,
            defaults={
                'license_id': 'B4500800',
                'driver_name': 'P.A.Nirmal Bandara',
                'home_address': '512,A Peradeniya Road, Kandy',
                'license_issue_date': date(2018, 10, 18),
                'license_expire_date': date(2026, 10, 16),
                'class_of_vehicle': 'A1,A,B1,B,G1'
            }
        )
        if created:
            self.stdout.write('Driver profile created')
        
        # Create sample MTD user
        self.stdout.write('Creating MTD user...')
        mtd_user, created = User.objects.get_or_create(
            email='mtd@stfms.com',
            defaults={
                'username': 'mtd',
                'user_type': 'mtd',
                'status': 'verified',
                'code': 0
            }
        )
        if created:
            mtd_user.set_password('password123')
            mtd_user.save()
            self.stdout.write('MTD user created')
        else:
            self.stdout.write('MTD user already exists')
        
        # Create MTD profile
        mtd_profile, created = MTD.objects.get_or_create(user=mtd_user)
        if created:
            self.stdout.write('MTD profile created')
        
        # Create sample revenue licenses
        self.stdout.write('Creating revenue licenses...')
        revenue_licenses_data = [
            {
                'vehicle_no': 'CPAAE0000',
                'reference_no': '1112135',
                'vehicle_type': 'Car',
                'fuel_type': 'Petrol',
                'owner_name': 'Gayan Bandara',
                'owner_address': 'C/145,Kandy Road, Pilimathalawa.',
                'issue_date': date(2021, 6, 11),
                'expire_date': date(2022, 9, 14)
            },
            {
                'vehicle_no': 'WPBE5264',
                'reference_no': '12348591',
                'vehicle_type': 'Bus',
                'fuel_type': 'Diesel',
                'owner_name': 'Nimal Bandara',
                'owner_address': 'Nugawala, Mawanella',
                'issue_date': date(2021, 8, 1),
                'expire_date': date(2022, 8, 2)
            }
        ]
        
        for license_data in revenue_licenses_data:
            license_obj, created = RevenueLicense.objects.get_or_create(
                vehicle_no=license_data['vehicle_no'],
                defaults=license_data
            )
            if created:
                self.stdout.write(f'Revenue license created: {license_data["vehicle_no"]}')
        
        self.stdout.write(self.style.SUCCESS('Database population completed successfully!'))
        self.stdout.write('\nDefault login credentials:')
        self.stdout.write('Admin: stfmssample@gmail.com / password123')
        self.stdout.write('TPO: P55555@stfms.com / password123')
        self.stdout.write('Driver: B4500800@gmail.com / password123')
        self.stdout.write('MTD: mtd@stfms.com / password123')
