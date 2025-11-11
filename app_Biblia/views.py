from django.shortcuts import render, redirect, get_object_or_404
# Importamos los 6 modelos
from .models import (
    ClienteGlobal, 
    Pedido, 
    DetallePedido, 
    Categoria, 
    Proveedor, 
    Producto
)

def inicio_biblias(request):
    return render(request, 'inicio.html')

# ===================
# VISTAS PARA CLIENTE
# ===================
def agregar_cliente(request):
    if request.method == 'POST':
        ClienteGlobal.objects.create(
            nombre=request.POST.get('nombre'),
            apellido=request.POST.get('apellido'),
            email=request.POST.get('email'),
            fecha_nacimiento=request.POST.get('fecha_nacimiento') or None, # Añadido
            pais_residencia=request.POST.get('pais_residencia'),
            codigo_postal=request.POST.get('codigo_postal'), # Añadido
            telefono=request.POST.get('telefono') # Añadido
        )
        return redirect('ver_clientes')
    return render(request, 'cliente/agregar_cliente.html')

def ver_clientes(request):
    clientes = ClienteGlobal.objects.all()
    return render(request, 'cliente/ver_clientes.html', {'clientes': clientes})

def actualizar_cliente(request, id):
    cliente = get_object_or_404(ClienteGlobal, id=id)
    return render(request, 'cliente/actualizar_cliente.html', {'cliente': cliente})

def realizar_actualizacion_cliente(request, id):
    cliente = get_object_or_404(ClienteGlobal, id=id)
    if request.method == 'POST':
        cliente.nombre = request.POST.get('nombre')
        cliente.apellido = request.POST.get('apellido')
        cliente.email = request.POST.get('email')
        cliente.fecha_nacimiento = request.POST.get('fecha_nacimiento') or None # Añadido
        cliente.pais_residencia = request.POST.get('pais_residencia')
        cliente.codigo_postal = request.POST.get('codigo_postal') # Añadido
        cliente.telefono = request.POST.get('telefono') # Añadido
        cliente.save()
        return redirect('ver_clientes')
    return render(request, 'cliente/actualizar_cliente.html', {'cliente': cliente})

def borrar_cliente(request, id):
    cliente = get_object_or_404(ClienteGlobal, id=id)
    if request.method == 'POST':
        cliente.delete()
        return redirect('ver_clientes')
    return render(request, 'cliente/borrar_cliente.html', {'cliente': cliente})

# ===================
# VISTAS PARA PEDIDO
# ===================
def ver_pedidos(request):
    pedidos = Pedido.objects.all().order_by('-fecha_hora')
    return render(request, 'pedido/ver_pedidos.html', {'pedidos': pedidos})

def agregar_pedido(request):
    clientes = ClienteGlobal.objects.all() 
    if request.method == 'POST':
        cliente_obj = get_object_or_404(ClienteGlobal, id=request.POST.get('cliente'))
        Pedido.objects.create(
            cliente=cliente_obj,
            total_neto=request.POST.get('total_neto', 0),
            metodo_pago=request.POST.get('metodo_pago'),
            estado_pedido=request.POST.get('estado_pedido', 'Pendiente'),
            impuesto_total=request.POST.get('impuesto_total', 0),
            costo_envio=request.POST.get('costo_envio', 0),
            direccion_envio=request.POST.get('direccion_envio')
        )
        return redirect('ver_pedidos')
    return render(request, 'pedido/agregar_pedido.html', {'clientes': clientes})

def actualizar_pedido(request, id):
    pedido = get_object_or_404(Pedido, id=id)
    clientes = ClienteGlobal.objects.all()
    context = {'pedido': pedido, 'clientes': clientes}
    return render(request, 'pedido/actualizar_pedido.html', context)

def realizar_actualizacion_pedido(request, id):
    pedido = get_object_or_404(Pedido, id=id)
    if request.method == 'POST':
        pedido.cliente = get_object_or_404(ClienteGlobal, id=request.POST.get('cliente'))
        pedido.total_neto = request.POST.get('total_neto')
        pedido.metodo_pago = request.POST.get('metodo_pago')
        pedido.estado_pedido = request.POST.get('estado_pedido')
        pedido.impuesto_total = request.POST.get('impuesto_total')
        pedido.costo_envio = request.POST.get('costo_envio')
        pedido.direccion_envio = request.POST.get('direccion_envio')
        pedido.save()
        return redirect('ver_pedidos')
    clientes = ClienteGlobal.objects.all()
    return render(request, 'pedido/actualizar_pedido.html', {'pedido': pedido, 'clientes': clientes})

def borrar_pedido(request, id):
    pedido = get_object_or_404(Pedido, id=id)
    if request.method == 'POST':
        pedido.delete()
        return redirect('ver_pedidos')
    return render(request, 'pedido/borrar_pedido.html', {'pedido': pedido})

# ===================
# VISTAS PARA DETALLE_PEDIDO
# ===================
def ver_detalles(request):
    detalles = DetallePedido.objects.all().order_by('pedido', 'numero_linea')
    return render(request, 'detalle_pedido/ver_detalles.html', {'detalles': detalles})

def agregar_detalle_pedido(request):
    pedidos = Pedido.objects.all() 
    productos = Producto.objects.all() 
    if request.method == 'POST':
        pedido_obj = get_object_or_404(Pedido, id=request.POST.get('pedido'))
        producto_obj = get_object_or_404(Producto, id=request.POST.get('producto')) 

        DetallePedido.objects.create(
            pedido=pedido_obj,
            producto=producto_obj, 
            numero_linea=request.POST.get('numero_linea'),
            cantidad=request.POST.get('cantidad', 1),
            precio_venta_unitario=request.POST.get('precio_venta_unitario', 0),
            subtotal_detalle=request.POST.get('subtotal_detalle', 0),
            porcentaje_descuento=request.POST.get('porcentaje_descuento', 0),
            impuesto_detalle=request.POST.get('impuesto_detalle', 0),
            notas_item=request.POST.get('notas_item')
        )
        return redirect('ver_detalles')
    
    context = {'pedidos': pedidos, 'productos': productos}
    return render(request, 'detalle_pedido/agregar_detalle_pedido.html', context)

def actualizar_detalle_pedido(request, id):
    detalle = get_object_or_404(DetallePedido, id=id)
    pedidos = Pedido.objects.all()
    productos = Producto.objects.all() 
    context = {'detalle': detalle, 'pedidos': pedidos, 'productos': productos}
    return render(request, 'detalle_pedido/actualizar_detalle_pedido.html', context)

def realizar_actualizacion_detalle_pedido(request, id):
    detalle = get_object_or_404(DetallePedido, id=id)
    if request.method == 'POST':
        detalle.pedido = get_object_or_404(Pedido, id=request.POST.get('pedido'))
        detalle.producto = get_object_or_404(Producto, id=request.POST.get('producto')) 
        detalle.numero_linea = request.POST.get('numero_linea')
        detalle.cantidad = request.POST.get('cantidad')
        detalle.precio_venta_unitario = request.POST.get('precio_venta_unitario')
        detalle.subtotal_detalle = request.POST.get('subtotal_detalle')
        detalle.porcentaje_descuento = request.POST.get('porcentaje_descuento')
        detalle.impuesto_detalle = request.POST.get('impuesto_detalle')
        detalle.notas_item = request.POST.get('notas_item')
        detalle.save()
        return redirect('ver_detalles')
    
    pedidos = Pedido.objects.all()
    productos = Producto.objects.all() 
    context = {'detalle': detalle, 'pedidos': pedidos, 'productos': productos}
    return render(request, 'detalle_pedido/actualizar_detalle_pedido.html', context)

def borrar_detalle_pedido(request, id):
    detalle = get_object_or_404(DetallePedido, id=id)
    if request.method == 'POST':
        detalle.delete()
        return redirect('ver_detalles')
    return render(request, 'detalle_pedido/borrar_detalle_pedido.html', {'detalle': detalle})

# ===================
# VISTAS PARA CATEGORIA
# ===================
def ver_categorias(request):
    categorias = Categoria.objects.all()
    return render(request, 'categoria/ver_categorias.html', {'categorias': categorias})

def agregar_categoria(request):
    if request.method == 'POST':
        Categoria.objects.create(
            nombre_categoria=request.POST.get('nombre_categoria'),
            descripcion_categoria=request.POST.get('descripcion_categoria')
        )
        return redirect('ver_categorias')
    return render(request, 'categoria/agregar_categoria.html')

def actualizar_categoria(request, id):
    categoria = get_object_or_404(Categoria, id=id)
    return render(request, 'categoria/actualizar_categoria.html', {'categoria': categoria})

def realizar_actualizacion_categoria(request, id):
    categoria = get_object_or_404(Categoria, id=id)
    if request.method == 'POST':
        categoria.nombre_categoria = request.POST.get('nombre_categoria')
        categoria.descripcion_categoria = request.POST.get('descripcion_categoria')
        categoria.save()
        return redirect('ver_categorias')
    return render(request, 'categoria/actualizar_categoria.html', {'categoria': categoria})

def borrar_categoria(request, id):
    categoria = get_object_or_404(Categoria, id=id)
    if request.method == 'POST':
        categoria.delete()
        return redirect('ver_categorias')
    return render(request, 'categoria/borrar_categoria.html', {'categoria': categoria})

# ===================
# VISTAS PARA PROVEEDOR
# ===================
def ver_proveedores(request):
    proveedores = Proveedor.objects.all()
    return render(request, 'proveedor/ver_proveedores.html', {'proveedores': proveedores})

def agregar_proveedor(request):
    if request.method == 'POST':
        Proveedor.objects.create(
            nombre_proveedor=request.POST.get('nombre_proveedor'),
            persona_contacto=request.POST.get('persona_contacto'),
            telefono_contacto=request.POST.get('telefono_contacto'),
            email_contacto=request.POST.get('email_contacto'),
            direccion_proveedor=request.POST.get('direccion_proveedor')
        )
        return redirect('ver_proveedores')
    return render(request, 'proveedor/agregar_proveedor.html')

def actualizar_proveedor(request, id):
    proveedor = get_object_or_404(Proveedor, id=id)
    return render(request, 'proveedor/actualizar_proveedor.html', {'proveedor': proveedor})

def realizar_actualizacion_proveedor(request, id):
    proveedor = get_object_or_404(Proveedor, id=id)
    if request.method == 'POST':
        proveedor.nombre_proveedor = request.POST.get('nombre_proveedor')
        proveedor.persona_contacto = request.POST.get('persona_contacto')
        proveedor.telefono_contacto = request.POST.get('telefono_contacto')
        proveedor.email_contacto = request.POST.get('email_contacto')
        proveedor.direccion_proveedor = request.POST.get('direccion_proveedor')
        proveedor.save()
        return redirect('ver_proveedores')
    return render(request, 'proveedor/actualizar_proveedor.html', {'proveedor': proveedor})

def borrar_proveedor(request, id):
    proveedor = get_object_or_404(Proveedor, id=id)
    if request.method == 'POST':
        proveedor.delete()
        return redirect('ver_proveedores')
    return render(request, 'proveedor/borrar_proveedor.html', {'proveedor': proveedor})

# ===================
# VISTAS PARA PRODUCTO (Corregidas)
# ===================
def ver_productos(request):
    productos = Producto.objects.all()
    return render(request, 'producto/ver_productos.html', {'productos': productos})

def agregar_producto(request):
    categorias = Categoria.objects.all()
    proveedores = Proveedor.objects.all()
    if request.method == 'POST':
        categoria_obj = get_object_or_404(Categoria, id=request.POST.get('categoria'))
        proveedor_obj = get_object_or_404(Proveedor, id=request.POST.get('proveedor'))
        
        Producto.objects.create(
            nombre_producto=request.POST.get('nombre_producto'),
            # --- CAMPO CORREGIDO ---
            descripcion_producto=request.POST.get('descripcion_producto'),
            precio_unitario=request.POST.get('precio_unitario', 0),
            stock_actual=request.POST.get('stock_actual', 0),
            proveedor=proveedor_obj,
            categoria=categoria_obj
        )
        return redirect('ver_productos')
    
    context = {'categorias': categorias, 'proveedores': proveedores}
    return render(request, 'producto/agregar_producto.html', context)

def actualizar_producto(request, id):
    producto = get_object_or_404(Producto, id=id)
    categorias = Categoria.objects.all()
    proveedores = Proveedor.objects.all()
    context = {
        'producto': producto,
        'categorias': categorias,
        'proveedores': proveedores
    }
    return render(request, 'producto/actualizar_producto.html', context)

def realizar_actualizacion_producto(request, id):
    producto = get_object_or_404(Producto, id=id)
    if request.method == 'POST':
        producto.nombre_producto = request.POST.get('nombre_producto')
        # --- CAMPO CORREGIDO ---
        producto.descripcion_producto = request.POST.get('descripcion_producto')
        producto.precio_unitario = request.POST.get('precio_unitario')
        producto.stock_actual = request.POST.get('stock_actual')
        producto.categoria = get_object_or_404(Categoria, id=request.POST.get('categoria'))
        producto.proveedor = get_object_or_404(Proveedor, id=request.POST.get('proveedor'))
        producto.save()
        return redirect('ver_productos')
    
    categorias = Categoria.objects.all()
    proveedores = Proveedor.objects.all()
    context = {
        'producto': producto,
        'categorias': categorias,
        'proveedores': proveedores
    }
    return render(request, 'producto/actualizar_producto.html', context)

def borrar_producto(request, id):
    producto = get_object_or_404(Producto, id=id)
    if request.method == 'POST':
        producto.delete()
        return redirect('ver_productos')
    return render(request, 'producto/borrar_producto.html', {'producto': producto})