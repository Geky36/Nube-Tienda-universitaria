"""Crea la política de privacidad inicial, necesaria para registrar usuarios."""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from tienda.models import PrivacyPolicy

politica, creada = PrivacyPolicy.objects.get_or_create(
    version='v1.0.0',
    defaults={'content': 'Los datos registrados se usan solo para las pruebas académicas de TiendaUniversitaria.'},
)
print('Política creada:' if creada else 'La política ya existía:', politica.version)
