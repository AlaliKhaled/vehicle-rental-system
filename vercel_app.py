import sys
import os

# إضافة مجلد backend للمسار لكي يراه Vercel
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from config.wsgi import application

# تصدير التطبيق لـ Vercel
app = application