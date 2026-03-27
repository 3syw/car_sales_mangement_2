import os

# Fallback for hosts that don't inject DJANGO_SETTINGS_MODULE.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings_production')

from core.wsgi import application

# Some platforms look specifically for `app` in app.py.
app = application
