import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth import get_user_model
User = get_user_model()

username = 'testadmin'
email = 'test@example.com'
password = 'Testpass123'

if not User.objects.filter(username=username).exists():
    User.objects.create_superuser(username=username, email=email, password=password)
    print('Created superuser:', username)
else:
    u = User.objects.get(username=username)
    u.set_password(password)
    u.save()
    print('Updated password for existing user:', username)
