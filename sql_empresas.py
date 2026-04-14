import pyodbc

# ─── Configurações ────────────────────────────────────────────────────────────

SQL_SERVER = "10.16.33.38"
SQL_DB     = "GrupoRoma_DealernetWF"
SQL_USER   = "POWERBI3"
SQL_PASS   = "GFDCBer#erDfyHji"

DRIVERS = [
    "ODBC Driver 17 for SQL Server",
    "ODBC Driver 18 for SQL Server",
    "SQL Server Native Client 11.0",
    "SQL Server",
]

# ─── Conexão ──────────────────────────────────────────────────────────────────

def _montar_conn_str(driver: str) -> str:
    return (
        f"DRIVER={{{driver}}};"
        f"SERVER={SQL_SERVER};DATABASE={SQL_DB};"
        f"UID={SQL_USER};PWD={SQL_PASS};"
        "TrustServerCertificate=yes;"
    )


def _conectar() -> pyodbc.Connection:
    for driver in DRIVERS:
        try:
            return pyodbc.connect(_montar_conn_str(driver), timeout=10)
        except pyodbc.Error:
            pass
    raise ConnectionError(f"Nenhum driver ODBC funcionou. Instalados: {pyodbc.drivers()}")


# ─── Consultas ────────────────────────────────────────────────────────────────

def buscar_todas_empresas() -> list[str]:
    """Retorna a lista de todas as empresas cadastradas, em ordem alfabética."""
    SQL = """
        SELECT DISTINCT Empresa_Nome
        FROM Empresa
        ORDER BY Empresa_Nome
    """
    conn = _conectar()
    try:
        cur = conn.cursor()
        cur.execute(SQL)
        return [row[0] for row in cur.fetchall()]
    finally:
        cur.close()
        conn.close()

