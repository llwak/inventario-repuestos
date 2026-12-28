from django.db import models
from django.core.exceptions import ValidationError


class Categoria(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True, null=True)
    activo = models.BooleanField(default=True)
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Categoría"
        verbose_name_plural = "Categorías"
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre


class Producto(models.Model):
    codigo = models.CharField(max_length=50, unique=True, blank=True)
    codigo_barras = models.CharField(max_length=100, blank=True, null=True)
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField(blank=True, null=True)
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="productos"
    )
    marca = models.CharField(max_length=100, blank=True, null=True)
    modelo = models.CharField(max_length=100, blank=True, null=True)
    anio = models.CharField(max_length=50, blank=True, null=True)
    referencia = models.CharField(max_length=100, blank=True, null=True)
    compatibilidad = models.TextField(
        blank=True,
        null=True,
        help_text="Ejemplo: Chevrolet Spark 2015-2020, Renault Logan 2018"
    )
    ubicacion = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        help_text="Ejemplo: Estante A2, Bodega 1"
    )
    foto = models.ImageField(upload_to="productos/", blank=True, null=True)
    stock_actual = models.IntegerField(default=0)
    stock_minimo = models.IntegerField(default=0)
    precio_compra = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    precio_venta = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    activo = models.BooleanField(default=True)
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"
        ordering = ["nombre"]

    def save(self, *args, **kwargs):
        if not self.codigo:
            ultimo_producto = Producto.objects.order_by("-id").first()
            siguiente_id = 1

            if ultimo_producto:
                siguiente_id = ultimo_producto.id + 1

            self.codigo = f"REP-{siguiente_id:05d}"

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"

    @property
    def bajo_stock(self):
        return self.stock_actual <= self.stock_minimo

    @property
    def valor_inventario(self):
        return self.stock_actual * self.precio_compra


class Cliente(models.Model):
    nombre = models.CharField(max_length=150)
    documento = models.CharField(max_length=50, blank=True, null=True)
    telefono = models.CharField(max_length=50, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    placa = models.CharField(max_length=20, blank=True, null=True)
    observaciones = models.TextField(blank=True, null=True)
    activo = models.BooleanField(default=True)
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre


class Venta(models.Model):
    METODOS_PAGO = [
        ("efectivo", "Efectivo"),
        ("transferencia", "Transferencia"),
        ("tarjeta", "Tarjeta"),
        ("mixto", "Mixto"),
    ]

    ESTADOS = [
        ("finalizada", "Finalizada"),
        ("anulada", "Anulada"),
    ]

    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="ventas"
    )
    metodo_pago = models.CharField(max_length=30, choices=METODOS_PAGO, default="efectivo")
    subtotal = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    descuento = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    estado = models.CharField(max_length=30, choices=ESTADOS, default="finalizada")
    observaciones = models.TextField(blank=True, null=True)
    creada_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Venta"
        verbose_name_plural = "Ventas"
        ordering = ["-creada_en"]

    def __str__(self):
        return f"Venta #{self.id} - ${self.total}"

    def recalcular_totales(self):
        subtotal = sum(detalle.total_linea for detalle in self.detalles.all())
        self.subtotal = subtotal
        self.total = subtotal - self.descuento
        if self.total < 0:
            self.total = 0
        self.save(update_fields=["subtotal", "total"])


class DetalleVenta(models.Model):
    venta = models.ForeignKey(
        Venta,
        on_delete=models.CASCADE,
        related_name="detalles"
    )
    producto = models.ForeignKey(
        Producto,
        on_delete=models.PROTECT,
        related_name="detalles_venta"
    )
    cantidad = models.PositiveIntegerField(default=1)
    precio_unitario = models.DecimalField(max_digits=12, decimal_places=2)
    total_linea = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    class Meta:
        verbose_name = "Detalle de venta"
        verbose_name_plural = "Detalles de venta"

    def clean(self):
        if self.producto and self.cantidad > self.producto.stock_actual:
            raise ValidationError(
                f"No hay stock suficiente para {self.producto.nombre}. Stock disponible: {self.producto.stock_actual}"
            )

    def save(self, *args, **kwargs):
        self.full_clean()

        if not self.precio_unitario:
            self.precio_unitario = self.producto.precio_venta

        self.total_linea = self.cantidad * self.precio_unitario

        es_nuevo = self.pk is None

        super().save(*args, **kwargs)

        if es_nuevo:
            self.producto.stock_actual -= self.cantidad
            self.producto.save(update_fields=["stock_actual"])

        self.venta.recalcular_totales()

    def __str__(self):
        return f"{self.producto.nombre} x {self.cantidad}"
