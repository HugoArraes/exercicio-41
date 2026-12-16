# Exercício 4.1 — API REST de uma aplicação de TODO list

API REST mínima de uma lista de tarefas ("todo items"), com armazenamento em memória e os verbos HTTP `POST`, `GET` e `PUT`.

## Requisitos

- Python ≥ 3.10
- pip
- curl (para testar a API)

## Instalação

```bash
pip install -r requirements.txt
```

## Como rodar

```bash
uvicorn app.main:app --port 8000
```

A API fica disponível em <http://localhost:8000>. O store é em memória e começa vazio a cada reinício do processo; o primeiro `POST /tarefas` cria a tarefa de `id` 1.

## Contrato da API

Recurso tarefa:

```json
{ "id": 1, "titulo": "estudar APIs", "concluida": false }
```

| Método | Rota | Corpo de entrada | Resposta (status + corpo) |
|---|---|---|---|
| GET | `/health` | — | `200 {"status":"ok"}` |
| POST | `/tarefas` | `{"titulo": "<str>"}` | `201 {"id":<int>,"titulo":"<str>","concluida":false}` |
| GET | `/tarefas/{id}` | — | `200` a tarefa; `404` se não existe |
| GET | `/tarefas` | — | `200 [ ...tarefas... ]` |
| PUT | `/tarefas/{id}` | `{"titulo": "<str>", "concluida": <bool>}` | `200` a tarefa atualizada; `404` se não existe |

Regras:

- O `id` autoincrementa começando em `1`.
- `concluida` começa `false` no `POST`.
- O `PUT` substitui `titulo` e `concluida` e devolve a tarefa atualizada.
- Os nomes dos campos são exatamente `id`, `titulo` e `concluida`.

## Teste manual

Em outro terminal, com a API rodando:

```bash
curl -s http://localhost:8000/health

curl -s -X POST http://localhost:8000/tarefas \
  -H "Content-Type: application/json" \
  -d '{"titulo":"estudar APIs"}'

curl -s http://localhost:8000/tarefas/1

curl -s http://localhost:8000/tarefas

curl -s -X PUT http://localhost:8000/tarefas/1 \
  -H "Content-Type: application/json" \
  -d '{"titulo":"estudar APIs REST","concluida":true}'
```

Respostas esperadas:

```json
{"status":"ok"}
{"id":1,"titulo":"estudar APIs","concluida":false}
{"id":1,"titulo":"estudar APIs","concluida":false}
[{"id":1,"titulo":"estudar APIs","concluida":false}]
{"id":1,"titulo":"estudar APIs REST","concluida":true}
```

## Estrutura do repositório

```text
.
├── app/
│   ├── __init__.py
│   └── main.py            # API REST
├── requirements.txt       # fastapi e uvicorn
├── README.md
└── .autograde-exercise    # 4.1
```
