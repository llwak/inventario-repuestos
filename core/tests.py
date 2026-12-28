from decimal import Decimal
from io import StringIO
from django.core.exceptions import ValidationError
from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import TestCase, override_settings
from django.urls import reverse

from .models import Producto, Venta, DetalleVenta


@override_settings(ALLOWED_HOSTS=["testserver"])
class OperacionInventarioTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("cargar_demo", stdout=StringIO())

    def test_venta_descuenta_unidades_y_calcula_el_total(self):
        self.assertEqual(Producto.objects.get(referencia="PF-220").stock_actual, 2)
        self.assertEqual(Venta.objects.get().total, Decimal("299000"))

    def test_rechaza_venta_sin_existencias(self):
        articulo = Producto.objects.get(referencia="PF-220")
        with self.assertRaises(ValidationError):
            DetalleVenta.objects.create(venta=Venta.objects.get(), producto=articulo,
                                      cantidad=3, precio_unitario=articulo.precio_venta)
        articulo.refresh_from_db()
        self.assertEqual(articulo.stock_actual, 2)
        self.assertEqual(Venta.objects.get().total, Decimal("299000"))

    def test_tablero_cuenta_los_minimos_y_valora_al_costo(self):
        datos = self.client.get(reverse("core:dashboard")).context
        self.assertEqual(datos["productos_bajo_stock"], 2)
        self.assertEqual(datos["total_productos"], 6)
        self.assertEqual(datos["inventario_valorizado"], Decimal("1843600"))

    def test_busqueda_por_compatibilidad(self):
        r = self.client.get(reverse("core:productos_lista"), {"q": "SUV"})
        self.assertEqual({p.referencia for p in r.context["productos"]}, {"PF-220", "DF-116"})

    def test_busqueda_de_cliente_por_placa(self):
        r = self.client.get(reverse("core:clientes_lista"), {"q": "demo01"})
        self.assertEqual(r.context["clientes"].count(), 1)

    def test_demo_no_mezcla_datos(self):
        with self.assertRaises(CommandError):
            call_command("cargar_demo", stdout=StringIO())
        self.assertEqual(Producto.objects.count(), 6)
