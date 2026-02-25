import sys
import os
import django

# 1. إضافة مجلد backend للمسار لكي يراه Vercel
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

# 2. تهيئة إعدادات Django للعمل على السيرفر
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

# 3. استيراد تطبيق WSGI للتشغيل الحقيقي
from config.wsgi import application

# تصدير التطبيق لـ Vercel
app = application