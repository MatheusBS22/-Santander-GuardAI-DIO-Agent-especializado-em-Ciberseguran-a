import sqlite3


def fazer_login(usuario, senha):
    """Autentica um usuário com consulta parametrizada.

    Os valores de entrada são sempre passados como parâmetros, nunca
    concatenados na SQL, então não podem alterar a estrutura da query.
    """
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."

    if len(usuario) > 150 or len(senha) > 256:
        return "Acesso Negado."

    conexao = sqlite3.connect('banco_de_dados.db')
    try:
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT 1 FROM usuarios WHERE username = ? AND password = ?",
            (usuario, senha),
        )
        resultado = cursor.fetchone()
    finally:
        conexao.close()

    if resultado:
        return "Acesso Permitido!"
    return "Acesso Negado."