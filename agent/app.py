import sqlite3


def fazer_login(usuario, senha):
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado"
    if not usuario or not senha:
        return "Acesso Negado"

    conexao = sqlite3.connect("banco-de_dados.db")

    try:
        resultado = conexao.execute(
            "SELECT 1 FROM usuarios WHERE username = ? AND password = ? LIMIT 1",
            (usuario, senha),
        ).fetchone()
    finally:
        conexao.close()

    return "Acesso Permitido" if resultado else "Acesso Negado"