from django.db import models

# ===================
# MODELO: CLIENTE_GLOBAL
# ===================
class ClienteGlobal(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    email = models.CharField(max_length=255, unique=True)
    fecha_nacimiento = models.DateField(null=True, blank=True)
    pais_residencia = models.CharField(max_length=100)
    codigo_postal = models.CharField(max_length=15, null=True, blank=True)
    telefono = models.CharField(max_length=20, null=True, blank=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido} ({self.email})"

# ===================
# MODELO: PEDIDO
# ===================
class Pedido(models.Model):
    fecha_hora = models.DateTimeField(auto_now_add=True)
    total_neto = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    metodo_pago = models.CharField(max_length=50)
    estado_pedido = models.CharField(max_length=50, default='Pendiente')
    impuesto_total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    costo_envio = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    direccion_envio = models.CharField(max_length=255)
    cliente = models.ForeignKey(
        ClienteGlobal,
        on_delete=models.CASCADE,
        related_name="pedidos"
    )

    def __str__(self):
        return f"Pedido #{self.pk} - Cliente: {self.cliente.apellido}"

# ===================
# MODELO: CATEGORIA
# ===================
class Categoria(models.Model):
    nombre_categoria = models.CharField(max_length=100, unique=True)
    descripcion_categoria = models.TextField(blank=True, null=True) 

    class Meta:
        verbose_name_plural = "Categorías"
        ordering = ['nombre_categoria']

    def __str__(self):
        return self.nombre_categoria

# ===================
# MODELO: PROVEEDOR
# ===================
class Proveedor(models.Model):
    nombre_proveedor = models.CharField(max_length=150, unique=True)
    persona_contacto = models.CharField(max_length=100, blank=True, null=True)
    telefono_contacto = models.CharField(max_length=20, blank=True, null=True)
    email_contacto = models.EmailField(max_length=254, blank=True, null=True)
    direccion_proveedor = models.CharField(max_length=255, blank=True, null=True)
    
    class Meta:
        verbose_name_plural = "Proveedores"
        ordering = ['nombre_proveedor']
        
    def __str__(self):
        return self.nombre_proveedor

# ===================
# MODELO: PRODUCTO (Campo corregido)
# ===================
class Producto(models.Model):
    nombre_producto = models.CharField(max_length=200)
    # --- CAMPO CORREGIDO ---
    # Renombrado de 'descripcion' a 'descripcion_producto' para coincidir con el diagrama
    descripcion_producto = models.TextField(blank=True, null=True)
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    stock_actual = models.PositiveIntegerField(default=0)
    
    proveedor = models.ForeignKey(
        Proveedor,
        on_delete=models.SET_NULL, 
        null=True,
        blank=True,
        related_name="productos"
    )
    
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.SET_NULL, 
        null=True,
        blank=True,
        related_name="productos"
    )
    
    class Meta:
        verbose_name_plural = "Productos"
        ordering = ['nombre_producto']
        
    def __str__(self):
        return self.nombre_producto

# ===================
# MODELO: DETALLE_PEDIDO
# ===================
class DetallePedido(models.Model):
    cantidad = models.PositiveIntegerField(default=1)
    precio_venta_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    subtotal_detalle = models.DecimalField(max_digits=10, decimal_places=2)
    porcentaje_descuento = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    impuesto_detalle = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    notas_item = models.CharField(max_length=255, blank=True, null=True)
    numero_linea = models.PositiveIntegerField()
    
    producto = models.ForeignKey(
        Producto,
        on_delete=models.CASCADE,
        related_name="detalles_pedido"
    )

    pedido = models.ForeignKey(
        Pedido,
        on_delete=models.CASCADE,
        related_name="detalles"
    )

    class Meta:
        verbose_name_plural = "Detalles de Pedido"
        ordering = ['pedido', 'numero_linea']

    def __str__(self):
        return f"Detalle de Pedido #{self.pedido.pk}, Línea {self.numero_linea}"