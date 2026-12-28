#!/usr/bin/env python3
"""Publica tudo no GitHub pela API personalizada do Anthony, num commit só.

Uso: python3 ferramentas/publicar_github.py "mensagem do commit em português"

Monta a árvore com todos os arquivos do projeto, cria o commit sobre a head
atual da main e move a ref. A Vercel publica sozinha a partir do push.
Nenhum token aparece aqui: a credencial registrada custom.github-api entra
como substituto pelo cofre, igual ao cliente oficial dela.
"""
import base64
import sys
from pathlib import Path

sys.path.insert(
    0, "/home/hatch/workspace/custom-connectors/custom.github-api/bin")
from client import request  # noqa: E402

REPO = "/repos/Ferreira16of/kids-channel"
RAIZ = Path(__file__).resolve().parent.parent
PADROES = ["README.md", "PLANEJAMENTO*.md", ".gitignore", "site/*", "site/fotos/*", "ferramentas/*.py",
           "ferramentas/dados/*"]


def arquivos():
    vistos = []
    for padrao in PADROES:
        for caminho in sorted(RAIZ.glob(padrao)):
            if caminho.is_file():
                vistos.append(caminho.relative_to(RAIZ).as_posix())
    return vistos


def main():
    mensagem = sys.argv[1] if len(sys.argv) > 1 else "Atualiza o Kids Channel"

    status, ref = request("GET", f"{REPO}/git/ref/heads/main")
    assert status == 200, f"ref main: HTTP {status} {ref}"
    head = ref["object"]["sha"]

    status, commit = request("GET", f"{REPO}/git/commits/{head}")
    assert status == 200, f"commit head: HTTP {status}"
    base_tree = commit["tree"]["sha"]

    lista = arquivos()
    arvore = []
    for caminho in lista:
        dados = (RAIZ / caminho).read_bytes()
        try:
            arvore.append({"path": caminho, "mode": "100644", "type": "blob",
                           "content": dados.decode("utf-8")})
        except UnicodeDecodeError:
            status, blob = request("POST", f"{REPO}/git/blobs",
                {"content": base64.b64encode(dados).decode(), "encoding": "base64"})
            assert status == 201, f"blob {caminho}: HTTP {status}"
            arvore.append({"path": caminho, "mode": "100644", "type": "blob",
                           "sha": blob["sha"]})
    status, nova_arvore = request(
        "POST", f"{REPO}/git/trees",
        {"base_tree": base_tree, "tree": arvore})
    assert status == 201, f"árvore: HTTP {status} {nova_arvore}"

    status, novo_commit = request(
        "POST", f"{REPO}/git/commits",
        {"message": mensagem, "tree": nova_arvore["sha"], "parents": [head]})
    assert status == 201, f"commit: HTTP {status} {novo_commit}"

    status, _ = request(
        "PATCH", f"{REPO}/git/refs/heads/main",
        {"sha": novo_commit["sha"], "force": False})
    assert status == 200, f"mover ref: HTTP {status}"

    print(f"publicado: {novo_commit['sha']} ({len(lista)} arquivos)")
    for caminho in lista:
        print(f"  {caminho}")


if __name__ == "__main__":
    main()
