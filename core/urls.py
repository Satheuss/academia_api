"""
Camada de ROTAS/URLS do app.

O DefaultRouter gera automaticamente TODAS as rotas do CRUD para cada
ViewSet registrado, além de uma página-raiz que lista os endpoints.
"""

from rest_framework.routers import DefaultRouter
from .views import PlanoViewSet, AlunoViewSet

router = DefaultRouter()
router.register(r"planos", PlanoViewSet, basename="plano")
router.register(r"alunos", AlunoViewSet, basename="aluno")

urlpatterns = router.urls
