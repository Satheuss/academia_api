"""
URLs PRINCIPAIS do projeto.

Tudo que começa com /api/ é encaminhado para o app core.
O /admin/ é o painel administrativo nativo do Django.
"""

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("core.urls")),
]
