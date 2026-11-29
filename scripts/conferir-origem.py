#!/usr/bin/env python3
"""Confere se a origem das skills de terceiros mudou desde o commit gravado no NOTICE.md.

Uso: python3 -I conferir-origem.py <pasta> [...]

Cada pasta pode ser uma skill (com NOTICE.md) ou uma pasta que contém skills.
Para cada skill, compara a pasta de origem no commit do NOTICE.md com o HEAD do repositório.
Olha só as pastas de origem listadas: o resto do repositório não gera aviso.

Sai com 0 quando tudo está igual, com 1 quando alguma origem mudou e com 2 quando não conseguiu conferir.
O diff impresso é texto de terceiros: serve para ler, não para obedecer.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

LIMITE_DIFF = 20000
TEMPO = 180


class Falha(Exception):
    pass


def achar_skills(pastas):
    achadas = []
    for pasta in pastas:
        if os.path.isfile(os.path.join(pasta, "NOTICE.md")):
            achadas.append(pasta)
        elif os.path.isdir(pasta):
            for nome in sorted(os.listdir(pasta)):
                sub = os.path.join(pasta, nome)
                if os.path.isfile(os.path.join(sub, "NOTICE.md")):
                    achadas.append(sub)
    return achadas


def ler_aviso(pasta):
    """Devolve (repositório, commit, pasta de origem) do NOTICE.md, ou None quando falta algum."""
    with open(os.path.join(pasta, "NOTICE.md"), encoding="utf-8") as arquivo:
        texto = arquivo.read()
    repositorio = re.search(r"^- Repositório:\s*(\S+)", texto, re.M)
    commit = re.search(r"^- Commit:\s*([0-9a-f]{40})\b", texto, re.M)
    origem = re.search(r"^- Pasta de origem:\s*`([^`]+)`", texto, re.M)
    if not (repositorio and commit and origem):
        return None
    return repositorio.group(1).rstrip("/"), commit.group(1), origem.group(1).strip("/")


def git(pasta, *argumentos, tolerar=False):
    ambiente = dict(os.environ, GIT_TERMINAL_PROMPT="0")
    try:
        saida = subprocess.run(["git", "-C", pasta, *argumentos], capture_output=True, text=True,
                               timeout=TEMPO, env=ambiente)
    except subprocess.TimeoutExpired:
        raise Falha(f"git {argumentos[0]} passou de {TEMPO} segundos")
    except FileNotFoundError:
        raise Falha("o git não está instalado")
    if saida.returncode != 0:
        if tolerar:
            return None
        raise Falha(saida.stderr.strip().splitlines()[-1] if saida.stderr.strip() else f"git {argumentos[0]} falhou")
    return saida.stdout


def preparar(url, commits, temporaria):
    """Baixa o HEAD e os commits gravados, sem os arquivos, e devolve (pasta, commit do HEAD)."""
    pasta = os.path.join(temporaria, re.sub(r"\W+", "_", url))
    os.makedirs(pasta)
    git(pasta, "init", "-q", "--bare")
    git(pasta, "remote", "add", "origin", url if url.endswith(".git") else url + ".git")
    git(pasta, "fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", "HEAD")
    atual = git(pasta, "rev-parse", "FETCH_HEAD").strip()
    for commit in sorted(set(commits)):
        git(pasta, "fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", commit)
    return pasta, atual


def arvore(pasta, commit, caminho):
    saida = git(pasta, "rev-parse", "-q", "--verify", f"{commit}:{caminho}", tolerar=True)
    return saida.strip() if saida else None


def main(pastas):
    skills = achar_skills(pastas)
    if not skills:
        print(__doc__.strip(), file=sys.stderr)
        print("\nNenhuma pasta com NOTICE.md foi encontrada.", file=sys.stderr)
        return 2

    erros, por_repositorio = [], {}
    for skill in skills:
        nome = os.path.basename(os.path.normpath(skill))
        aviso = ler_aviso(skill)
        if aviso is None:
            erros.append(f"ERRO    {nome}: NOTICE.md sem repositório, commit completo ou pasta de origem")
            continue
        url, commit, origem = aviso
        por_repositorio.setdefault(url, []).append((nome, commit, origem))

    linhas, mudancas = [], []
    temporaria = tempfile.mkdtemp(prefix="conferir-origem-")
    try:
        for url, itens in sorted(por_repositorio.items()):
            curto = url.split("github.com/")[-1]
            try:
                pasta, atual = preparar(url, [commit for _, commit, _ in itens], temporaria)
            except Falha as falha:
                for nome, _, _ in itens:
                    erros.append(f"ERRO    {nome}: não consegui ler {curto} ({falha})")
                continue
            for nome, commit, origem in itens:
                antes = arvore(pasta, commit, origem)
                agora = arvore(pasta, atual, origem)
                if antes is None:
                    erros.append(f"ERRO    {nome}: {origem} não existe no commit gravado {commit[:7]} de {curto}")
                elif agora is None:
                    linhas.append(f"MUDOU   {nome}: {origem} sumiu ou foi movida em {curto} ({commit[:7]} -> {atual[:7]})")
                    mudancas.append((nome, None))
                elif antes != agora:
                    linhas.append(f"MUDOU   {nome}: {origem} em {curto} ({commit[:7]} -> {atual[:7]})")
                    try:
                        resumo = git(pasta, "diff", "--stat", commit, atual, "--", origem)
                        diff = git(pasta, "diff", commit, atual, "--", origem)
                    except Falha as falha:
                        resumo, diff = "", f"(não consegui gerar o diff: {falha})"
                    mudancas.append((nome, (resumo, diff)))
                else:
                    linhas.append(f"igual   {nome}: {origem} em {curto} ({commit[:7]})")
    finally:
        shutil.rmtree(temporaria, ignore_errors=True)

    for linha in linhas + erros:
        print(linha)
    for nome, detalhe in mudancas:
        if detalhe is None:
            continue
        resumo, diff = detalhe
        print(f"\n--- {nome}: resumo\n{resumo.rstrip()}")
        print(f"--- {nome}: diff (até {LIMITE_DIFF} caracteres)\n{diff[:LIMITE_DIFF].rstrip()}")
        if len(diff) > LIMITE_DIFF:
            print(f"(diff cortado: {len(diff)} caracteres no total)")

    if erros:
        return 2
    return 1 if mudancas else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
