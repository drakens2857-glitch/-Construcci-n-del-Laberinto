import subprocess


def git(cmd):
    return subprocess.check_output(
        cmd,
        shell=True,
        text=True,
        encoding="utf-8",
        errors="ignore"
    ).strip()


def cesar(c, shift):
    if not c.isalpha():
        return c

    base = ord('A') if c.isupper() else ord('a')
    return chr((ord(c) - base + shift) % 26 + base)


llave = ""

commits = git(
    'git rev-list --reverse HEAD'
).splitlines()

for commit in commits:

    hash_completo = commit

    try:
        contenido = git(
            f'git show {commit}:nucleo.txt'
        )
    except subprocess.CalledProcessError:
        continue

    if not contenido:
        continue

    valor = int(hash_completo[:6], 16)

    numeros = sum(ch.isdigit() for ch in hash_completo)
    letras_af = sum(ch in "abcdef" for ch in hash_completo.lower())

    if valor % 2 == 0:
        caracter = contenido[0]
        resultado = cesar(caracter, numeros)
    else:
        caracter = contenido[-1]
        resultado = chr(ord(caracter) + letras_af)

    llave += resultado

    padres = git(
        f'git rev-list --parents -n 1 {commit}'
    ).split()

    if len(padres) > 2:
        llave = llave[::-1]

print(llave)