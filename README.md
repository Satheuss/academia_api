# Academia API — Django REST Framework

API REST para gestão de uma academia, desenvolvida em **Django + Django REST Framework**.
Possui dois CRUDs completos: **Planos** e **Alunos** (um aluno pode estar ligado a um plano).

> Trabalho VA3 — Seminário de Sistemas.

## Camadas do projeto

| Camada | Arquivo | Responsabilidade |
|--------|---------|------------------|
| Models | `core/models.py` | Define as tabelas `Plano` e `Aluno`. |
| Serializers | `core/serializers.py` | Converte objetos <-> JSON e valida dados. |
| Views | `core/views.py` | ViewSets com o CRUD completo. |
| Rotas/URLs | `core/urls.py` | Router que gera as rotas automaticamente. |

## Como rodar (passo a passo)

Pré-requisito: ter o **Python 3.10+** instalado.

1. Abra o terminal na pasta do projeto (onde fica o `manage.py`).

2. Crie e ative um ambiente virtual:

   **Windows (PowerShell):**
   ```powershell
   python -m venv venv
   venv\Scripts\activate
   ```

   **Linux / macOS:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

4. Crie o banco (aplica as migrations):
   ```bash
   python manage.py migrate
   ```

5. (Opcional) Crie um usuário para acessar o painel admin:
   ```bash
   python manage.py createsuperuser
   ```

6. Suba o servidor:
   ```bash
   python manage.py runserver
   ```

7. Acesse no navegador:
   - API navegável: http://127.0.0.1:8000/api/
   - Planos: http://127.0.0.1:8000/api/planos/
   - Alunos: http://127.0.0.1:8000/api/alunos/
   - Admin: http://127.0.0.1:8000/admin/

## Endpoints (CRUD)

Para **Planos** (`/api/planos/`) e **Alunos** (`/api/alunos/`):

| Método | Rota | Ação |
|--------|------|------|
| GET | `/api/alunos/` | Listar |
| POST | `/api/alunos/` | Criar |
| GET | `/api/alunos/{id}/` | Detalhar |
| PUT | `/api/alunos/{id}/` | Editar (completo) |
| PATCH | `/api/alunos/{id}/` | Editar (parcial) |
| DELETE | `/api/alunos/{id}/` | Excluir |

Busca: `?search=texto` — Ordenação: `?ordering=campo`

### Exemplo de corpo (POST /api/planos/)
```json
{
  "nome": "Plano Mensal",
  "descricao": "Acesso livre à musculação",
  "valor_mensal": "99.90",
  "duracao_meses": 1
}
```

### Exemplo de corpo (POST /api/alunos/)
```json
{
  "nome": "Maria Souza",
  "email": "maria@email.com",
  "telefone": "61999999999",
  "plano": 1
}
```
