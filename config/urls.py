"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path
from drf_yasg import openapi
from drf_yasg.views import get_schema_view
from rest_framework import permissions

from core.api.views import health_check
from core.compartir import compartir_publicacion


schema_view = get_schema_view(
    openapi.Info(
        title="DJ Try API",
        default_version="v1",
        description="Documentacion interactiva de la API de DJ Try.",
        contact=openapi.Contact(email="KuriZd@Protonmail.com"),
        license=openapi.License(name="BSD License"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path('', health_check, name='health'),
    path('admin/', admin.site.urls),
    path('api/', include('core.api.urls')),
    # Fuera de /api/: es una pagina para rastreadores de vista previa, no JSON.
    path(
        'compartir/publicacion/<uuid:pk>/',
        compartir_publicacion,
        name='compartir-publicacion',
    ),
    path(
        'api/schema.<str:format>',
        schema_view.without_ui(cache_timeout=0),
        name='schema-json',
    ),
    path(
        'api/docs/',
        schema_view.with_ui('swagger', cache_timeout=0),
        name='schema-swagger-ui',
    ),
    path(
        'api/redoc/',
        schema_view.with_ui('redoc', cache_timeout=0),
        name='schema-redoc',
    ),
]
