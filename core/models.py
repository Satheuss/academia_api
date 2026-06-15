"""
Camada de MODELS.

Aqui ficam as classes que viram TABELAS no banco de dados.
Cada classe = uma tabela. Cada atributo = uma coluna.

O sistema da Academia tem duas entidades principais:
  - Plano: os planos de mensalidade que a academia oferece.
  - Aluno: os alunos matriculados (cada aluno pode ter um plano).
"""

from django.db import models


class Plano(models.Model):
    """Plano de mensalidade oferecido pela academia (ex: Mensal, Trimestral)."""

    nome = models.CharField("Nome do plano", max_length=100)
    descricao = models.TextField(
        "Descrição", blank=True, help_text="Detalhes do que o plano inclui."
    )
    valor_mensal = models.DecimalField("Valor mensal (R$)", max_digits=8, decimal_places=2)
    duracao_meses = models.PositiveIntegerField("Duração (meses)", default=1)
    ativo = models.BooleanField("Plano ativo?", default=True)
    # Campos de controle: preenchidos automaticamente pelo Django.
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Plano"
        verbose_name_plural = "Planos"
        ordering = ["nome"]

    def __str__(self):
        return f"{self.nome} (R$ {self.valor_mensal}/mês)"


class Aluno(models.Model):
    """Aluno matriculado na academia."""

    nome = models.CharField("Nome completo", max_length=150)
    email = models.EmailField("E-mail", unique=True)
    telefone = models.CharField("Telefone", max_length=20, blank=True)
    data_nascimento = models.DateField("Data de nascimento", null=True, blank=True)
    # RELACIONAMENTO: cada aluno pode estar ligado a um plano.
    # on_delete=SET_NULL => se o plano for apagado, o aluno NÃO é apagado;
    # o campo apenas fica vazio. Isso evita erros na demonstração.
    plano = models.ForeignKey(
        Plano,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="alunos",
        verbose_name="Plano contratado",
    )
    ativo = models.BooleanField("Matrícula ativa?", default=True)
    data_matricula = models.DateField("Data da matrícula", auto_now_add=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Aluno"
        verbose_name_plural = "Alunos"
        ordering = ["nome"]

    def __str__(self):
        return self.nome
