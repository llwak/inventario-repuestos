from django.urls import path
from . import views

app_name = "core"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),

    path("productos/", views.productos_lista, name="productos_lista"),
    path("productos/crear/", views.producto_crear, name="producto_crear"),
    path("productos/<int:producto_id>/editar/", views.producto_editar, name="producto_editar"),

    path("categorias/crear/", views.categoria_crear, name="categoria_crear"),

    path("clientes/", views.clientes_lista, name="clientes_lista"),
    path("clientes/crear/", views.cliente_crear, name="cliente_crear"),

    path("ventas/", views.ventas_lista, name="ventas_lista"),
    path("ventas/crear/", views.venta_crear, name="venta_crear"),
    path("ventas/<int:venta_id>/agregar-producto/", views.venta_agregar_producto, name="venta_agregar_producto"),
    path("ventas/<int:venta_id>/detalle/", views.venta_detalle, name="venta_detalle"),
]
