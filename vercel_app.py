import sys
import os
import django

# 1. إضافة مجلد backend للمسار لضمان رؤية المجلدات الفرعية (vehicles, bookings, etc.)
# هذا يحل مشكلة الـ Import Errors التي ظهرت في السجلات (line 2 in urls.py)
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

# 2. تهيئة إعدادات Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

# 3. استيراد تطبيق WSGI لتشغيله كمحرك أساسي على Vercel
from config.wsgi import application
app = application