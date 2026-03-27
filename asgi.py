import os

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings_production')

from core.asgi import application
