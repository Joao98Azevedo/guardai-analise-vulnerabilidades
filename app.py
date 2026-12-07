import sqlite3


def init_db():
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
    cursor.execute("INSERT INTO users (username, password) VALUES ('admin', 'lab_pass_123')")
    conn.commit()
    return conn


def login_seguro(conn, username: str, password: str) -> bool:
    cursor = conn.cursor()
    # Consulta parametrizada: separa a instrução SQL dos parâmetros informados
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    cursor.execute(query, (username, password))
    return cursor.fetchone() is not None


if __name__ == "__main__":
    conexao = init_db()
    print("Login válido:", login_seguro(conexao, "admin", "lab_pass_123"))
    print("Tentativa de SQLi bloqueada:", login_seguro(conexao, "admin' --", "qualquer"))
