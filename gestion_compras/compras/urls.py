from rest_framework.routers import DefaultRouter
from .views import (
    ProveedorViewSet,
    ProductoViewSet,
    OrdenCompraViewSet
)
from django.contrib import admin
from django.urls import path
from . import views  # si la vista está en el mismo nivel

urlpatterns = [
    path('', views.inicio, name='inicio'),  # 👈 ESTA LÍNEA
    path('admin/', admin.site.urls),
]
router = DefaultRouter()
router.register(r'proveedores', ProveedorViewSet)
router.register(r'productos', ProductoViewSet)
router.register(r'ordenes', OrdenCompraViewSet)

urlpatterns = router.urls