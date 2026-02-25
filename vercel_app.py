import sys
import os
import django
from django.core.management import call_command

# إضافة المجلد للمسار
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

# تهيئة Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

# محاولة تنفيذ الهجرة (Migration) آلياً عند التشغيل
try:
    print("Running migrations...")
    call_command('migrate', interactive=False)
    print("Migrations completed successfully!")
except Exception as e:
    print(f"Migration failed: {e}")

# استيراد التطبيق
from config.wsgi import application
app = application