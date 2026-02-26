import sys
import os
import django
from django.core.management import call_command

# تهيئة المسارات
BASE_DIR = os.path.dirname(__file__)
sys.path.append(os.path.join(BASE_DIR, 'backend'))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

# --- الجزء الحاسم لتفعيل الموقع ---
try:
    print("Checking database tables...")
    call_command('migrate', interactive=False)
    print("Database is ready!")
except Exception as e:
    print(f"Migration error: {e}")
# ---------------------------------

from config.wsgi import application
app = application