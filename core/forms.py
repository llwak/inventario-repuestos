from django import forms
from .models import Producto, Categoria, Cliente, Venta, DetalleVenta


class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ["nombre", "descripcion", "activo"]

        labels = {
            "nombre": "Nombre",
            "descripcion": "Descripción",
            "activo": "Activo",
        }

        widgets = {
            "nombre": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Ej: Frenos"
            }),
            "descripcion": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 3,
                "placeholder": "Descripción de la categoría"
            }),
            "activo": forms.CheckboxInput(attrs={
                "class": "checkbox"
            }),
        }


class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto

        fields = [
            "codigo_barras",
            "nombre",
            "descripcion",
            "categoria",
            "marca",
            "modelo",
            "anio",
            "referencia",
            "compatibilidad",
            "ubicacion",
            "foto",
            "stock_actual",
            "stock_minimo",
            "precio_compra",
            "precio_venta",
            "activo",
        ]

        labels = {
            "codigo_barras": "Código de barras",
            "nombre": "Nombre",
            "descripcion": "Descripción",
            "categoria": "Categoría",
            "marca": "Marca",
            "modelo": "Modelo",
            "anio": "Año",
            "referencia": "Referencia",
            "compatibilidad": "Compatibilidad",
            "ubicacion": "Ubicación / estante",
            "foto": "Foto del producto o ubicación",
            "stock_actual": "Stock actual",
            "stock_minimo": "Stock mínimo",
            "precio_compra": "Precio compra",
            "precio_venta": "Precio venta",
            "activo": "Activo",
        }

        widgets = {
            "codigo_barras": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Código de barras"
            }),
            "nombre": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Nombre del repuesto"
            }),
            "descripcion": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 3,
                "placeholder": "Descripción del repuesto"
            }),
            "categoria": forms.Select(attrs={
                "class": "form-control"
            }),
            "marca": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Ej: Chevrolet, Renault, Toyota"
            }),
            "modelo": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Ej: Spark, Logan, Corolla"
            }),
            "anio": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Ej: 2015-2020 o 2022"
            }),
            "referencia": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Referencia del repuesto"
            }),
            "compatibilidad": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 3,
                "placeholder": "Ej: Chevrolet Spark 2015-2020"
            }),
            "ubicacion": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Ej: Estante A2, Bodega 1, Vitrina 3"
            }),
            "foto": forms.ClearableFileInput(attrs={
                "class": "form-control"
            }),
            "stock_actual": forms.NumberInput(attrs={
                "class": "form-control",
                "min": "0"
            }),
            "stock_minimo": forms.NumberInput(attrs={
                "class": "form-control",
                "min": "0"
            }),
            "precio_compra": forms.NumberInput(attrs={
                "class": "form-control",
                "min": "0",
                "step": "0.01"
            }),
            "precio_venta": forms.NumberInput(attrs={
                "class": "form-control",
                "min": "0",
                "step": "0.01"
            }),
            "activo": forms.CheckboxInput(attrs={
                "class": "checkbox"
            }),
        }

    def clean_stock_actual(self):
        stock_actual = self.cleaned_data.get("stock_actual")

        if stock_actual is not None and stock_actual < 0:
            raise forms.ValidationError("El stock actual no puede ser negativo.")

        return stock_actual

    def clean_stock_minimo(self):
        stock_minimo = self.cleaned_data.get("stock_minimo")

        if stock_minimo is not None and stock_minimo < 0:
            raise forms.ValidationError("El stock mínimo no puede ser negativo.")

        return stock_minimo

    def clean_precio_compra(self):
        precio_compra = self.cleaned_data.get("precio_compra")

        if precio_compra is not None and precio_compra < 0:
            raise forms.ValidationError("El precio de compra no puede ser negativo.")

        return precio_compra

    def clean_precio_venta(self):
        precio_venta = self.cleaned_data.get("precio_venta")

        if precio_venta is not None and precio_venta < 0:
            raise forms.ValidationError("El precio de venta no puede ser negativo.")

        return precio_venta


class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente

        fields = [
            "nombre",
            "documento",
            "telefono",
            "email",
            "placa",
            "observaciones",
            "activo",
        ]

        labels = {
            "nombre": "Nombre",
            "documento": "Documento",
            "telefono": "Teléfono",
            "email": "Correo electrónico",
            "placa": "Placa",
            "observaciones": "Observaciones",
            "activo": "Activo",
        }

        widgets = {
            "nombre": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Nombre del cliente"
            }),
            "documento": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Documento"
            }),
            "telefono": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Teléfono o WhatsApp"
            }),
            "email": forms.EmailInput(attrs={
                "class": "form-control",
                "placeholder": "Correo electrónico"
            }),
            "placa": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Placa del vehículo"
            }),
            "observaciones": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 3,
                "placeholder": "Observaciones del cliente"
            }),
            "activo": forms.CheckboxInput(attrs={
                "class": "checkbox"
            }),
        }


class VentaForm(forms.ModelForm):
    class Meta:
        model = Venta

        fields = [
            "cliente",
            "metodo_pago",
            "descuento",
            "observaciones",
        ]

        labels = {
            "cliente": "Cliente",
            "metodo_pago": "Método de pago",
            "descuento": "Descuento",
            "observaciones": "Observaciones",
        }

        widgets = {
            "cliente": forms.Select(attrs={
                "class": "form-control"
            }),
            "metodo_pago": forms.Select(attrs={
                "class": "form-control"
            }),
            "descuento": forms.NumberInput(attrs={
                "class": "form-control",
                "min": "0",
                "step": "0.01"
            }),
            "observaciones": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 3,
                "placeholder": "Observaciones de la venta"
            }),
        }

    def clean_descuento(self):
        descuento = self.cleaned_data.get("descuento")

        if descuento is not None and descuento < 0:
            raise forms.ValidationError("El descuento no puede ser negativo.")

        return descuento


class DetalleVentaForm(forms.ModelForm):
    class Meta:
        model = DetalleVenta

        fields = [
            "producto",
            "cantidad",
            "precio_unitario",
        ]

        labels = {
            "producto": "Producto",
            "cantidad": "Cantidad",
            "precio_unitario": "Precio unitario",
        }

        widgets = {
            "producto": forms.Select(attrs={
                "class": "form-control"
            }),
            "cantidad": forms.NumberInput(attrs={
                "class": "form-control",
                "min": "1"
            }),
            "precio_unitario": forms.NumberInput(attrs={
                "class": "form-control",
                "min": "0",
                "step": "0.01"
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["producto"].queryset = Producto.objects.filter(
            activo=True,
            stock_actual__gt=0
        ).order_by("nombre")

        self.fields["producto"].empty_label = "Seleccione un producto"

    def clean_cantidad(self):
        cantidad = self.cleaned_data.get("cantidad")

        if cantidad is not None and cantidad <= 0:
            raise forms.ValidationError("La cantidad debe ser mayor a cero.")

        return cantidad

    def clean_precio_unitario(self):
        precio_unitario = self.cleaned_data.get("precio_unitario")

        if precio_unitario is not None and precio_unitario < 0:
            raise forms.ValidationError("El precio unitario no puede ser negativo.")

        return precio_unitario
