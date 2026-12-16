"""Teste de fumaça do contrato HTTP da API (usa apenas a biblioteca padrão)."""

import json
import sys
import urllib.error
import urllib.request

BASE_URL = "http://localhost:8000"


def requisitar(metodo: str, caminho: str, corpo: dict | None = None):
    dados = None
    cabecalhos = {}
    if corpo is not None:
        dados = json.dumps(corpo).encode("utf-8")
        cabecalhos["Content-Type"] = "application/json"

    req = urllib.request.Request(
        f"{BASE_URL}{caminho}", data=dados, headers=cabecalhos, method=metodo
    )
    try:
        with urllib.request.urlopen(req) as resposta:
            return resposta.status, json.loads(resposta.read())
    except urllib.error.HTTPError as erro:
        return erro.code, json.loads(erro.read())


def main() -> int:
    status, corpo = requisitar("GET", "/health")
    assert status == 200 and corpo == {"status": "ok"}, (status, corpo)

    status, criada = requisitar("POST", "/tarefas", {"titulo": "estudar APIs"})
    assert status == 201, (status, criada)
    assert isinstance(criada["id"], int), criada
    assert criada["titulo"] == "estudar APIs", criada
    assert criada["concluida"] is False, criada

    id_tarefa = criada["id"]

    status, obtida = requisitar("GET", f"/tarefas/{id_tarefa}")
    assert status == 200 and obtida == criada, (status, obtida)

    status, lista = requisitar("GET", "/tarefas")
    assert status == 200 and criada in lista, (status, lista)

    atualizada_esperada = {
        "id": id_tarefa,
        "titulo": "estudar APIs REST",
        "concluida": True,
    }
    status, atualizada = requisitar(
        "PUT",
        f"/tarefas/{id_tarefa}",
        {"titulo": "estudar APIs REST", "concluida": True},
    )
    assert status == 200 and atualizada == atualizada_esperada, (status, atualizada)

    status, _ = requisitar("GET", "/tarefas/999999")
    assert status == 404, status

    print("Contrato HTTP validado com sucesso.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
