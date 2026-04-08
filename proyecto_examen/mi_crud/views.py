from django.shortcuts import render, redirect, get_object_or_404
from .models import Producto, Categoria

def listar_productos(request):
    productos = Producto.objects.all()
    return render(request, 'mi_crud/listar.html', {'productos': productos})

def crear_producto(request):
    categorias = Categoria.objects.all()
    if request.method == 'POST':
        nombre = request.POST['nombre']
        descripcion = request.POST['descripcion']
        imagen = request.FILES.get('imagen')
        cat_id = request.POST['categoria']
        cat = Categoria.objects.get(id=cat_id)
        Producto.objects.create(nombre=nombre, descripcion=descripcion, imagen=imagen, categoria=cat)
        return redirect('listar')
    return render(request, 'mi_crud/form.html', {'categorias': categorias})

def editar_producto(request, id):
    prod = get_object_or_404(Producto, id=id)
    categorias = Categoria.objects.all()
    if request.method == 'POST':
        prod.nombre = request.POST['nombre']
        prod.descripcion = request.POST['descripcion']
        if request.FILES.get('imagen'):
            prod.imagen = request.FILES.get('imagen')
        prod.categoria = Categoria.objects.get(id=request.POST['categoria'])
        prod.save()
        return redirect('listar')
    return render(request, 'mi_crud/form.html', {'producto': prod, 'categorias': categorias})

def eliminar_producto(request, id):
    prod = get_object_or_404(Producto, id=id)
    prod.delete()
    return redirect('listar')