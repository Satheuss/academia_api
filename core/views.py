"""
Camada de VIEWS.

A view recebe a requisição HTTP e devolve a resposta.

Usamos ModelViewSet: uma única classe que já implementa o CRUD completo:
  - GET    /alunos/        -> listar (list)
  - POST   /alunos/        -> criar  (create)
  - GET    /alunos/{id}/   -> detalhar (retrieve)
  - PUT    /alunos/{id}/   -> editar por completo (update)
  - PATCH  /alunos/{id}/   -> editar parcialmente (partial_update)
  - DELETE /alunos/{id}/   -> excluir (destroy)

filter=SearchFilter habilita busca via ?search=... (recurso nativo do DRF).
"""

from rest_framework import viewsets, filters
from .models import Plano, Aluno
from .serializers import PlanoSerializer, AlunoSerializer


class PlanoViewSet(viewsets.ModelViewSet):
    """CRUD completo de Planos."""

    queryset = Plano.objects.all()
    serializer_class = PlanoSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["nome", "descricao"]
    ordering_fields = ["nome", "valor_mensal", "duracao_meses"]


class AlunoViewSet(viewsets.ModelViewSet):
    """CRUD completo de Alunos."""

    queryset = Aluno.objects.all()
    serializer_class = AlunoSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["nome", "email"]
    ordering_fields = ["nome", "data_matricula"]
