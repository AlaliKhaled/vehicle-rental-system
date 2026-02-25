import sys
import os
import django

# إضافة المجلد للمسار
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

# تهيئة Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

# استيراد التطبيق
from config.wsgi import application
app = application