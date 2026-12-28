from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from core.models import Categoria, Cliente, Producto, Venta, DetalleVenta


class Command(BaseCommand):
    help = "Carga una demostración en una base sin productos, clientes ni ventas."

    @transaction.atomic
    def handle(self, *args, **options):
        if any(model.objects.exists() for model in (Producto, Cliente, Venta, Categoria)):
            raise CommandError("El catálogo debe estar vacío. Se conservaron los registros existentes.")
        productos = []
        filas = [
            ("Filtros", "Filtro de aire", "Filtro A", "FA-101", "Sedán 1.6", 8, 2, 24000, 41000),
            ("Frenos", "Pastillas delanteras", "Freno B", "PF-220", "SUV 2.0", 4, 2, 78000, 129000),
            ("Filtros", "Filtro de aceite", "Filtro A", "FO-301", "Sedán 1.6", 14, 3, 12500, 20500),
            ("Encendido", "Bujía de encendido", "Motor C", "BE-721", "Sedán 1.6", 3, 3, 13000, 24000),
            ("Frenos", "Disco de freno", "Freno B", "DF-116", "SUV 2.0", 12, 4, 98000, 138000),
            ("Eléctrico", "Bombilla de faro", "Luz D", "LF-870", "Hatchback 1.4", 18, 5, 7200, 16000),
        ]
        for i, (tipo, nombre, marca, ref, uso, uds, minimo, costo, precio) in enumerate(filas, start=1):
            categoria, _ = Categoria.objects.get_or_create(nombre=tipo)
            productos.append(Producto.objects.create(
                categoria=categoria, nombre=nombre, marca=marca, referencia=ref,
                compatibilidad=uso, codigo_barras=f"DEMO{i:04d}", stock_actual=uds,
                stock_minimo=minimo, precio_compra=costo, precio_venta=precio,
            ))
        cliente = Cliente.objects.create(nombre="Cliente de demostración", placa="DEMO01")
        venta = Venta.objects.create(cliente=cliente, metodo_pago="tarjeta")
        for articulo, unidades in [(productos[1], 2), (productos[0], 1)]:
            DetalleVenta.objects.create(venta=venta, producto=articulo,
                                       cantidad=unidades, precio_unitario=articulo.precio_venta)
        self.stdout.write(self.style.SUCCESS("Demostración cargada. Todos los datos son ficticios."))
