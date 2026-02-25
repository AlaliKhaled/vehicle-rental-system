import sys
import os
import traceback

# 1. محاولة تهيئة Django مع طباعة أي خطأ يحدث فوراً
try:
    # إضافة مجلد backend للمسار
    sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))
    
    import django
    from django.core.management import call_command
    
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
    django.setup()
    
    print("Django initialized successfully") # ستظهر في الـ Logs إذا نجح

    # 2. استيراد التطبيق
    from config.wsgi import application
    app = application

except Exception as e:
    # هذا الجزء هو الأهم: سيطبع الخطأ الحقيقي بالتفصيل في الـ Logs
    print("!!! CRITICAL ERROR DURING INITIALIZATION !!!")
    print(traceback.format_exc())
    
    # تعريف تطبيق وهمي لكي لا ينهار Vercel قبل قراءة السجلات
    async def app(scope, receive, send):
        pass