#!/usr/bin/env python3
"""Confere pastas de skill contra os limites do OpenBot e os trincos de invocação.

Uso: python3 -I conferir-skill.py <pasta-da-skill> [...]

Imprime uma linha por skill e uma linha por problema.
Sai com 0 quando todas passam, com 1 quando alguma falha e com 2 em erro de uso.
"""
import os
import re
import sys

LIMITE_NOME = 80
LIMITE_DESCRICAO = 500
LIMITE_ARQUIVOS = 200
LIMITE_BYTES = 10 * 1024 * 1024
COMPACTADOS = (".zip", ".tar", ".gz", ".tgz", ".bz2", ".xz", ".7z", ".rar")


def ler(caminho):
    with open(caminho, encoding="utf-8") as arquivo:
        return arquivo.read()


def frontmatter(texto):
    """Devolve os campos de topo do frontmatter, ou None quando ele não existe."""
    bloco = re.match(r"^---\n(.*?)\n---\n", texto, re.S)
    if not bloco:
        return None
    campos, chave = {}, None
    for linha in bloco.group(1).split("\n"):
        campo = re.match(r"^([A-Za-z][\w-]*):\s?(.*)$", linha)
        if campo:
            chave = campo.group(1)
            campos[chave] = campo.group(2).strip()
        elif chave and linha.startswith((" ", "\t")):
            campos[chave] = (campos[chave] + " " + linha.strip()).strip()
    for chave, valor in campos.items():
        valor = re.sub(r"^[>|][-+]?\s*", "", valor)
        if len(valor) >= 2 and valor[0] == valor[-1] and valor[0] in "\"'":
            aspas = valor[0]
            valor = valor[1:-1]
            if aspas == '"':
                valor = valor.replace('\\"', '"').replace("\\\\", "\\")
        campos[chave] = valor
    return campos


def conferir(pasta):
    """Devolve (problemas, resumo) de uma pasta de skill."""
    problemas = []
    raiz = os.path.realpath(pasta)
    nome_pasta = os.path.basename(raiz)
    skill = os.path.join(raiz, "SKILL.md")
    if not os.path.isfile(skill):
        return ["falta o SKILL.md"], nome_pasta

    campos = frontmatter(ler(skill))
    if campos is None:
        return ["SKILL.md sem frontmatter"], nome_pasta
    nome = campos.get("name", "")
    descricao = campos.get("description", "")
    if not nome:
        problemas.append("frontmatter sem name")
    elif nome != nome_pasta:
        problemas.append(f"name '{nome}' difere da pasta '{nome_pasta}'")
    if len(nome) > LIMITE_NOME:
        problemas.append(f"name com {len(nome)} caracteres (limite {LIMITE_NOME})")
    if not descricao:
        problemas.append("frontmatter sem description")
    elif len(descricao) > LIMITE_DESCRICAO:
        problemas.append(f"description com {len(descricao)} caracteres (limite {LIMITE_DESCRICAO})")
    if "disable-model-invocation" in campos:
        problemas.append("disable-model-invocation no frontmatter: só o usuário aciona a skill")

    yaml = os.path.join(raiz, "agents", "openai.yaml")
    if os.path.isfile(yaml) and re.search(r"allow_implicit_invocation:\s*false", ler(yaml)):
        problemas.append("agents/openai.yaml com allow_implicit_invocation: false: só o usuário aciona a skill")

    arquivos = tamanho = 0
    for atual, pastas, nomes in os.walk(raiz):
        for item in pastas + nomes:
            caminho = os.path.join(atual, item)
            if os.path.islink(caminho):
                problemas.append(f"link simbólico: {os.path.relpath(caminho, raiz)}")
        for item in nomes:
            caminho = os.path.join(atual, item)
            relativo = os.path.relpath(caminho, raiz)
            if os.path.islink(caminho):
                continue
            arquivos += 1
            tamanho += os.path.getsize(caminho)
            if item == ".env" or item.startswith(".env."):
                problemas.append(f"arquivo de ambiente: {relativo}")
            if item.lower().endswith(COMPACTADOS):
                problemas.append(f"arquivo compactado: {relativo}")
            if item.lower().endswith(".md"):
                for alvo in re.findall(r"\]\(([^)\s]+)\)", ler(caminho)):
                    alvo = alvo.split("#")[0]
                    if not alvo or re.match(r"^[a-z][a-z0-9+.-]*:", alvo, re.I):
                        continue
                    if "." not in alvo and "/" not in alvo:
                        continue
                    destino = os.path.realpath(os.path.join(atual, alvo))
                    if not destino.startswith(raiz + os.sep):
                        problemas.append(f"link para fora da pasta em {relativo}: {alvo}")
                    elif not os.path.exists(destino):
                        problemas.append(f"link quebrado em {relativo}: {alvo}")
    if arquivos > LIMITE_ARQUIVOS:
        problemas.append(f"{arquivos} arquivos (limite {LIMITE_ARQUIVOS})")
    if tamanho > LIMITE_BYTES:
        problemas.append(f"{tamanho} bytes (limite {LIMITE_BYTES})")

    aviso = os.path.join(raiz, "NOTICE.md")
    if os.path.isfile(aviso) and not re.search(r"\b[0-9a-f]{40}\b", ler(aviso)):
        problemas.append("NOTICE.md sem o commit completo de origem")

    resumo = f"{nome or nome_pasta} (description {len(descricao)}/{LIMITE_DESCRICAO}, {arquivos} arquivos)"
    return problemas, resumo


def main(pastas):
    if not pastas:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    falhou = False
    for pasta in pastas:
        if not os.path.isdir(pasta):
            print(f"FALHA {pasta}\n  - não é uma pasta")
            falhou = True
            continue
        problemas, resumo = conferir(pasta)
        if problemas:
            falhou = True
            print(f"FALHA {resumo}")
            for problema in problemas:
                print(f"  - {problema}")
        else:
            print(f"ok    {resumo}")
    return 1 if falhou else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
