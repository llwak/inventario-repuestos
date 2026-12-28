from django.contrib import admin
from .models import Categoria, Producto, Cliente, Venta, DetalleVenta


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "activo", "creado_en")
    search_fields = ("nombre",)
    list_filter = ("activo",)


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = (
        "codigo",
        "nombre",
        "categoria",
        "marca",
        "referencia",
        "stock_actual",
        "stock_minimo",
        "precio_compra",
        "precio_venta",
        "activo",
    )
    search_fields = (
        "codigo",
        "codigo_barras",
        "nombre",
        "marca",
        "referencia",
        "compatibilidad",
    )
    list_filter = ("activo", "categoria", "marca")
    list_editable = ("stock_actual", "stock_minimo", "precio_compra", "precio_venta", "activo")


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ("nombre", "documento", "telefono", "placa", "activo", "creado_en")
    search_fields = ("nombre", "documento", "telefono", "placa")
    list_filter = ("activo",)


class DetalleVentaInline(admin.TabularInline):
    model = DetalleVenta
    extra = 0
    readonly_fields = ("total_linea",)


@admin.register(Venta)
class VentaAdmin(admin.ModelAdmin):
    list_display = ("id", "cliente", "metodo_pago", "subtotal", "descuento", "total", "estado", "creada_en")
    search_fields = ("cliente__nombre", "cliente__documento")
    list_filter = ("estado", "metodo_pago", "creada_en")
    inlines = [DetalleVentaInline]
