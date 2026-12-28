from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Sum, F, DecimalField, ExpressionWrapper, Q
from django.utils import timezone
from .models import Producto, Cliente, Venta, DetalleVenta
from .forms import ProductoForm, CategoriaForm, ClienteForm, VentaForm, DetalleVentaForm


def dashboard(request):
    hoy = timezone.localdate()

    total_productos = Producto.objects.filter(activo=True).count()

    productos_bajo_stock = Producto.objects.filter(
        activo=True,
        stock_actual__lte=F("stock_minimo")
    ).count()

    valor_expr = ExpressionWrapper(
        F("stock_actual") * F("precio_compra"),
        output_field=DecimalField(max_digits=14, decimal_places=2)
    )

    inventario_valorizado = Producto.objects.filter(
        activo=True
    ).aggregate(
        total=Sum(valor_expr)
    )["total"] or 0

    ventas_hoy = Venta.objects.filter(
        estado="finalizada",
        creada_en__date=hoy
    ).aggregate(
        total=Sum("total")
    )["total"] or 0

    context = {
        "total_productos": total_productos,
        "productos_bajo_stock": productos_bajo_stock,
        "inventario_valorizado": inventario_valorizado,
        "ventas_hoy": ventas_hoy,
    }

    return render(request, "core/dashboard.html", context)


def productos_lista(request):
    busqueda = request.GET.get("q", "").strip()

    productos = Producto.objects.select_related("categoria").all().order_by("nombre")

    if busqueda:
        productos = productos.filter(
            Q(codigo__icontains=busqueda) |
            Q(codigo_barras__icontains=busqueda) |
            Q(nombre__icontains=busqueda) |
            Q(marca__icontains=busqueda) |
            Q(referencia__icontains=busqueda) |
            Q(compatibilidad__icontains=busqueda)
        )

    context = {
        "productos": productos,
        "busqueda": busqueda,
    }

    return render(request, "core/productos_lista.html", context)


def producto_crear(request):
    if request.method == "POST":
        form = ProductoForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect("core:productos_lista")
    else:
        form = ProductoForm()

    context = {
        "form": form,
        "titulo": "Crear producto",
        "boton": "Guardar producto",
    }

    return render(request, "core/producto_form.html", context)


def producto_editar(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)

    if request.method == "POST":
        form = ProductoForm(request.POST, request.FILES, instance=producto)

        if form.is_valid():
            form.save()
            return redirect("core:productos_lista")
    else:
        form = ProductoForm(instance=producto)

    context = {
        "form": form,
        "titulo": "Editar producto",
        "boton": "Guardar cambios",
    }

    return render(request, "core/producto_form.html", context)


def categoria_crear(request):
    if request.method == "POST":
        form = CategoriaForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("core:producto_crear")
    else:
        form = CategoriaForm()

    context = {
        "form": form,
        "titulo": "Crear categoría",
        "boton": "Guardar categoría",
    }

    return render(request, "core/categoria_form.html", context)


def clientes_lista(request):
    busqueda = request.GET.get("q", "").strip()

    clientes = Cliente.objects.all().order_by("nombre")

    if busqueda:
        clientes = clientes.filter(
            Q(nombre__icontains=busqueda) |
            Q(documento__icontains=busqueda) |
            Q(telefono__icontains=busqueda) |
            Q(placa__icontains=busqueda)
        )

    context = {
        "clientes": clientes,
        "busqueda": busqueda,
    }

    return render(request, "core/clientes_lista.html", context)


def cliente_crear(request):
    if request.method == "POST":
        form = ClienteForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("core:clientes_lista")
    else:
        form = ClienteForm()

    context = {
        "form": form,
        "titulo": "Crear cliente",
        "boton": "Guardar cliente",
    }

    return render(request, "core/cliente_form.html", context)


def ventas_lista(request):
    ventas = Venta.objects.select_related("cliente").all().order_by("-creada_en")

    context = {
        "ventas": ventas,
    }

    return render(request, "core/ventas_lista.html", context)


def venta_crear(request):
    if request.method == "POST":
        form = VentaForm(request.POST)

        if form.is_valid():
            venta = form.save()
            return redirect("core:venta_agregar_producto", venta_id=venta.id)
    else:
        form = VentaForm()

    context = {
        "form": form,
        "titulo": "Nueva venta",
        "boton": "Continuar",
    }

    return render(request, "core/venta_form.html", context)


def venta_agregar_producto(request, venta_id):
    venta = get_object_or_404(Venta, id=venta_id)

    if request.method == "POST":
        form = DetalleVentaForm(request.POST)

        if form.is_valid():
            detalle = form.save(commit=False)
            detalle.venta = venta
            detalle.save()
            return redirect("core:venta_agregar_producto", venta_id=venta.id)
    else:
        form = DetalleVentaForm()

    context = {
        "venta": venta,
        "form": form,
    }

    return render(request, "core/venta_agregar_producto.html", context)


def venta_detalle(request, venta_id):
    venta = get_object_or_404(
        Venta.objects.select_related("cliente").prefetch_related("detalles__producto"),
        id=venta_id
    )

    context = {
        "venta": venta,
    }

    return render(request, "core/venta_detalle.html", context)
