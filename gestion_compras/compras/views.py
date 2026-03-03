from django.shortcuts import render
from django.http import HttpResponse
from rest_framework.viewsets import ModelViewSet
from .models import Proveedor, Producto, OrdenCompra
from .serializers import (
    ProveedorSerializer,
    ProductoSerializer,
    OrdenCompraSerializer
)
def inicio(request):
    return HttpResponse("Bienvenido a mi proyecto")

class ProveedorViewSet(ModelViewSet):
    queryset = Proveedor.objects.all()
    serializer_class = ProveedorSerializer
    
class ProductoViewSet(ModelViewSet):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer
    
class OrdenCompraViewSet(ModelViewSet):
    queryset = OrdenCompra.objects.all()
    serializer_class = OrdenCompraSerializer
