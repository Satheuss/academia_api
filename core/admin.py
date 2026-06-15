"""Registro dos models no painel administrativo do Django (/admin/)."""

from django.contrib import admin
from .models import Plano, Aluno


@admin.register(Plano)
class PlanoAdmin(admin.ModelAdmin):
    list_display = ("nome", "valor_mensal", "duracao_meses", "ativo")
    list_filter = ("ativo",)
    search_fields = ("nome",)


@admin.register(Aluno)
class AlunoAdmin(admin.ModelAdmin):
    list_display = ("nome", "email", "plano", "ativo", "data_matricula")
    list_filter = ("ativo", "plano")
    search_fields = ("nome", "email")
