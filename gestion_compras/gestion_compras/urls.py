from django.contrib import admin
from django.urls import path, include

from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi


schema_view = get_schema_view(
    openapi.Info(
        title="API Gestion de Compras",
        default_version='v1',
        description="Documentación de la API de proveedores, productos y órdenes de compra",
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)


urlpatterns = [
    path('admin/', admin.site.urls),

    # Rutas de la API
    path('api/', include('compras.urls')),

    # Swagger
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0)),
]