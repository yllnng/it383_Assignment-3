"""
Populate the project's SQLite DB with sample data: 15 Assets and 5 MaintenanceLog entries.
Run with: python populate_sample_data.py
"""
import os
import django
import random
from decimal import Decimal
from datetime import datetime, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from assets.models import Asset, MaintenanceLog, User

ASSET_TYPES = [code for code, _ in Asset.ASSET_TYPES]

def get_or_create_user(username, email=None, password='password'):
    user, created = User.objects.get_or_create(username=username, defaults={'email': email or f'{username}@example.com'})
    if created:
        user.set_password(password)
        user.save()
    return user


def main():
    print('Creating sample users...')
    admin = get_or_create_user('admin', 'admin@example.com', 'adminpass')
    u1 = get_or_create_user('juan', 'juan@example.com')
    u2 = get_or_create_user('maria', 'maria@example.com')
    u3 = get_or_create_user('oliver', 'oliver@example.com')
    users = [admin, u1, u2, u3, None]

    print('Creating sample assets...')
    Asset.objects.filter(name__startswith='SAMPLE-').delete()
    sample_assets = []
    for i in range(1, 16):
        name = f'SAMPLE-Asset-{i}'
        asset_type = random.choice(ASSET_TYPES)
        cost = Decimal(random.randrange(1000, 100000)) / Decimal('1.00')
        assigned = random.choice(users)
        asset, created = Asset.objects.get_or_create(
            name=name,
            defaults={
                'asset_type': asset_type,
                'cost': cost,
                'assigned_to': assigned,
            }
        )
        # if exists, update fields to ensure sample values
        if not created:
            asset.asset_type = asset_type
            asset.cost = cost
            asset.assigned_to = assigned
            asset.save()
        sample_assets.append(asset)

    print(f'Assets now in DB (sample created or updated): {len(sample_assets)}')

    print('Creating maintenance logs...')
    # Remove previous SAMPLE maintenance logs to avoid duplicates
    MaintenanceLog.objects.filter(description__startswith='SAMPLE MAINT').delete()

    for i in range(1, 6):
        asset = random.choice(sample_assets)
        service_date = datetime.now() - timedelta(days=random.randint(1, 400))
        description = f'SAMPLE MAINT {i} for {asset.name}'
        cost = Decimal(random.randrange(50, 5000)) / Decimal('1.00')
        MaintenanceLog.objects.create(asset=asset, service_date=service_date, description=description, cost=cost)

    total_assets = Asset.objects.count()
    total_logs = MaintenanceLog.objects.count()
    print(f'TOTAL ASSETS IN DB: {total_assets}')
    print(f'TOTAL MAINTENANCE LOGS IN DB: {total_logs}')
    print('\nSample population complete.')

if __name__ == '__main__':
    main()
