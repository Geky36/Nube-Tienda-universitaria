"""Muestra a qué servidor PostgreSQL está conectado el backend y cuántos registros hay."""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from django.db import connection
from tienda.models import Producto, Usuario

with connection.cursor() as cursor:
    cursor.execute('SELECT host(inet_server_addr()), split_part(version(), \' on \', 1)')
    ip, version = cursor.fetchone()
print('IP del servidor:', ip)
print('Motor:', version)
print('Productos:', Producto.objects.count())
print('Usuarios:', Usuario.objects.count())
