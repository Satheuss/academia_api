"""
Camada de SERIALIZERS.

O serializer é a "ponte" entre o banco e o JSON da API:
  - Na LEITURA: transforma um objeto do banco em JSON para enviar na resposta.
  - Na ESCRITA: valida o JSON recebido e transforma em objeto para salvar.

Usamos ModelSerializer, que cria os campos automaticamente a partir do Model.
"""

from rest_framework import serializers
from .models import Plano, Aluno


class PlanoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Plano
        fields = [
            "id",
            "nome",
            "descricao",
            "valor_mensal",
            "duracao_meses",
            "ativo",
            "criado_em",
            "atualizado_em",
        ]
        # Campos que a API mostra mas o usuário não pode editar.
        read_only_fields = ["criado_em", "atualizado_em"]


class AlunoSerializer(serializers.ModelSerializer):
    # Campo extra somente-leitura: mostra o NOME do plano (não só o id),
    # deixando a resposta mais legível. source="plano.nome" busca o nome
    # dentro do plano relacionado.
    plano_nome = serializers.ReadOnlyField(source="plano.nome")

    class Meta:
        model = Aluno
        fields = [
            "id",
            "nome",
            "email",
            "telefone",
            "data_nascimento",
            "plano",        # aqui o cliente envia/recebe o ID do plano
            "plano_nome",   # e aqui a API devolve o nome do plano por conveniência
            "ativo",
            "data_matricula",
            "criado_em",
            "atualizado_em",
        ]
        read_only_fields = ["data_matricula", "criado_em", "atualizado_em"]
