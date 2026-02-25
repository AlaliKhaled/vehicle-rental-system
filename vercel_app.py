import sys
import os
import django
from django.core.management import call_command

# 1. إضافة مجلد backend للمسار لكي يراه Vercel
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

# 2. تهيئة إعدادات Django للعمل خارج البيئة المحلية
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

# 3. تنفيذ الـ Migration تلقائياً لإنشاء الجداول في قاعدة البيانات
# هذا الجزء يحل مشكلة الانهيار (500) بسبب عدم وجود جداول
try:
    print("Running migrations...")
    call_command('migrate', interactive=False)
except Exception as e:
    print(f"Migration error: {e}")

# 4. استيراد تطبيق WSGI بعد التهيئة
from config.wsgi import application

# تصدير التطبيق لـ Vercel
app = application