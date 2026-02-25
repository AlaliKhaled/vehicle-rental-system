import sys
import os
import django

# إضافة مجلد backend للمسار
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

# تهيئة إعدادات Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

# استيراد التطبيق للتشغيل
from config.wsgi import application
app = application