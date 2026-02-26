import sys
import os
import django

# تحديد المسار الأساسي للمشروع
BASE_DIR = os.path.dirname(__file__)
backend_path = os.path.join(BASE_DIR, 'backend')

# إضافة مجلد backend ومجلد المشروع الداخلي للمسار
if backend_path not in sys.path:
    sys.path.append(backend_path)

# تهيئة Django باستخدام المسار المطلق للموديول
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

# الآن استيراد الـ WSGI بعد تهيئة كل شيء
from config.wsgi import application
app = application