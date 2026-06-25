import random
import json
import os

ARQUIVO = "data/usuarios.json"

# garante pasta e arquivo
os.makedirs("data", exist_ok=True)
if not os.path.exists(ARQUIVO):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump({}, f, indent=4)


def carregar_usuarios():
    with open(ARQUIVO, "r", encoding="utf-8") as f:
        return json.load(f)


def salvar_usuarios(usuarios):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(usuarios, f, indent=4)


def login(user, senha):
    if not user or not senha:
        return False, "Informe usuário e senha"

    usuarios = carregar_usuarios()

    if user not in usuarios:
        return False, "Usuário não encontrado"

    if usuarios[user]["senha"] == senha:
        return True, f"Bem-vindo de volta, {user}!"
    else:
        return False, "Senha incorreta"


def cadastrar(user, senha=None, auto=False):
    if not user:
        return False, "Informe um nome de usuário"

    usuarios = carregar_usuarios()

    if user in usuarios:
        return False, "Usuário já existe"

    if auto:
        caracteres = "zaq12xvfr4bgr5nht5!@#$%&*"
        senha = "".join(random.choice(caracteres) for _ in range(15))
    elif not senha:
        return False, "Informe uma senha ou marque a geração automática"

    usuarios[user] = {"senha": senha}
    salvar_usuarios(usuarios)

    return True, senha
