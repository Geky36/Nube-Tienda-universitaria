"""Carga los 12 productos del catálogo con su foto.

Patrón Strategy: Django elige dónde están las fotos (carpeta media/ o Amazon S3)
según la configuración, y este script funciona igual en los dos casos.
"""
import os
from decimal import Decimal
from pathlib import Path

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")
django.setup()

from django.conf import settings
from django.core.files import File
from django.core.files.storage import default_storage

from tienda.models import CategoriaProducto as Cat, Producto

# código, nombre, precio, categoría, foto
PRODUCTOS = [
    ("SKU-001", "Kit Universitario UNL (Chompa Oficial + Cuaderno)", "45.50", Cat.SOUVENIR, "kit-unl.webp"),
    ("SKU-002", "Cuaderno Tapa Dura Premium A4", "12.50", Cat.ACADEMICO,
     "cuaderno-5-materias-180-hojas-grande-norma-D_NQ_NP_812534-MCO42522040957_072020-V.webp"),
    ("SKU-003", "Miel de Abeja 500ml Quinta Experimental", "8.00", Cat.AGRICOLA, "miel.webp"),
    ("SKU-004", "Mochila Porta Laptop Resistente", "32.00", Cat.ACADEMICO,
     "mochila-totto-crayoles-3yj_9400078_15270184_xl.webp"),
    ("SKU-005", "Remera Algodón Clásica Logo Grande", "18.90", Cat.TEXTIL,
     "ssrcoclassic_teewomens_02fafafa_ca443f4786frontproduct_squarex600.1.webp"),
    ("SKU-006", "Taza Cerámica UNL", "8.50", Cat.SOUVENIR, "taza-unl.webp"),
    ("SKU-007", "Termo Acero Inoxidable 1L Edición Especial", "32.00", Cat.SOUVENIR,
     "Termo_Bremen_de_Acero_Inoxidable_con_Pico_Cebador_360_Azul.webp"),
    ("SKU-008", "Gorra Bordada UNL", "10.00", Cat.TEXTIL, "gorra-unl.webp"),
    ("SKU-009", "Esfero Metálico UNL", "3.50", Cat.ACADEMICO, "esfero-unl.webp"),
    ("SKU-010", "Bolso de Tela UNL", "7.00", Cat.SOUVENIR, "bolso-unl.webp"),
    ("SKU-011", "Café Molido 400g Quinta Experimental", "6.50", Cat.AGRICOLA, "cafe-400g.webp"),
    ("SKU-012", "Mermelada de Mora 250g", "4.00", Cat.AGRICOLA, "mermelada-mora.webp"),
]


def obtener_foto(archivo):
    """Devuelve la ruta de la foto; si falta en el almacenamiento, la sube."""
    ruta = f"productos/{archivo}"
    if default_storage.exists(ruta):
        return ruta
    local = Path(settings.BASE_DIR) / "media" / ruta
    if local.exists():
        with local.open("rb") as contenido:
            return default_storage.save(ruta, File(contenido))
    print(f"  Falta la foto: {ruta}")
    return ""


for codigo, nombre, precio, categoria, foto in PRODUCTOS:
    _, creado = Producto.objects.update_or_create(
        codigo=codigo,
        defaults={
            "nombre": nombre,
            "descripcion": f"{nombre} de excelente calidad.",
            "precio": Decimal(precio),
            "categoria": categoria,
            "stock": 100,
            "is_activo": True,
            "imagen": obtener_foto(foto),
        },
    )
    print("Creado:" if creado else "Actualizado:", nombre)

print("Total de productos:", Producto.objects.count())
