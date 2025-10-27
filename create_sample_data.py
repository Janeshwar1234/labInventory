"""
Create sample lab data for testing
Run: python create_sample_data.py
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'labInventory.settings')
django.setup()

from compmangement.models import Lab, ComputerUnit, CustomUser

def create_sample_data():
    print("Creating sample lab data...")
    
    # Create a test user if it doesn't exist
    test_user, created = CustomUser.objects.get_or_create(
        email='test@example.com',
        defaults={
            'full_name': 'Test User',
            'is_active': True
        }
    )
    if created:
        test_user.set_password('Test123!')
        test_user.save()
        print(f"Created test user: {test_user.email}")
    else:
        print(f"Test user already exists: {test_user.email}")
    
    # Create a sample lab
    lab, created = Lab.objects.get_or_create(
        lab_name='CS-205',
        defaults={
            'num_computers': 25,
            'num_monitors': 25,
            'num_mouse': 25,
            'num_keyboards': 25,
            'num_chairs': 25,
            'num_cables': 30,
            'num_cpu': 25,
            'issues_in_lab': 'All systems operational. Power outlets working correctly.',
            'future_requirements': 'Upgrade to latest OS versions. Install additional software for advanced programming courses.',
            'immediate_requirements': 'Replace 2 damaged monitors in Unit 3 and Unit 7.',
            'created_by': test_user
        }
    )
    
    if created:
        print(f"Created sample lab: {lab.lab_name}")
        
        # Create computer units for the lab
        units_data = [
            {'unit': 1, 'assigned_to': 'Dr. Smith', 'is_working': True, 'issue': ''},
            {'unit': 2, 'assigned_to': 'Dr. Smith', 'is_working': True, 'issue': ''},
            {'unit': 3, 'assigned_to': 'Dr. Johnson', 'is_working': False, 'issue': 'Monitor flickering'},
            {'unit': 4, 'assigned_to': 'Dr. Johnson', 'is_working': True, 'issue': ''},
            {'unit': 5, 'assigned_to': 'Unassigned', 'is_working': True, 'issue': ''},
            {'unit': 6, 'assigned_to': 'Unassigned', 'is_working': True, 'issue': ''},
            {'unit': 7, 'assigned_to': 'Dr. Williams', 'is_working': False, 'issue': 'No display on monitor'},
            {'unit': 8, 'assigned_to': 'Dr. Williams', 'is_working': True, 'issue': ''},
            {'unit': 9, 'assigned_to': 'Unassigned', 'is_working': True, 'issue': ''},
            {'unit': 10, 'assigned_to': 'Unassigned', 'is_working': True, 'issue': ''},
        ]
        
        for unit_data in units_data:
            ComputerUnit.objects.create(
                lab=lab,
                unit_number=unit_data['unit'],
                assigned_to=unit_data['assigned_to'],
                is_working=unit_data['is_working'],
                issue_description=unit_data['issue']
            )
        
        print(f"Created {len(units_data)} computer units for lab {lab.lab_name}")
    else:
        print(f"Lab already exists: {lab.lab_name}")
        # Count existing units
        unit_count = ComputerUnit.objects.filter(lab=lab).count()
        print(f"  Lab has {unit_count} computer units")
    
    print("\nSample data created successfully!")
    print(f"\nYou can now:")
    print(f"1. Login with: {test_user.email} / Test123!")
    print(f"2. Visit: http://127.0.0.1:8000/view_lab/?labId=CS-205")
    print(f"3. Or view all labs at: http://127.0.0.1:8000/api/inventory/")

if __name__ == '__main__':
    create_sample_data()

