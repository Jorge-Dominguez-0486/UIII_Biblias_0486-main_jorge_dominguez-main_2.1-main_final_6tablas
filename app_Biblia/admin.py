from django.contrib import admin
# Importamos los 6 modelos
from .models import (
    ClienteGlobal, 
    Pedido, 
    DetallePedido, 
    Categoria, 
    Proveedor, 
    Producto
)

admin.site.register(ClienteGlobal)
admin.site.register(Pedido)
admin.site.register(DetallePedido)
admin.site.register(Categoria)
admin.site.register(Proveedor)
admin.site.register(Producto)