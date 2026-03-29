"""
Módulo de conexão com banco de dados PostgreSQL.

Responsável por:
- Criar conexão com o banco (engine)
- Testar conexão
- Executar queries auxiliares
"""

import os
from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError


# ============================================
# CONFIGURAÇÕES (ENV OU PADRÃO)
# ============================================

DB_USER = os.getenv("POSTGRES_USER", "postgres")
DB_PASSWORD = os.getenv("POSTGRES_PASSWORD", "123456")
DB_HOST = os.getenv("POSTGRES_HOST", "localhost")
DB_PORT = os.getenv("POSTGRES_PORT", "5432")
DB_NAME = os.getenv("POSTGRES_DB", "iot")


# ============================================
# CRIAR ENGINE (CONEXÃO)
# ============================================

def get_engine():
    db_url = os.getenv(
        "DATABASE_URL",
        "postgresql://user:password@localhost:5432/iot_db"
    )
    return create_engine(db_url)


# ============================================
# TESTAR CONEXÃO
# ============================================

def test_connection():
    """
    Testa se a conexão com o banco está funcionando.
    """
    try:
        engine = get_engine()
        with engine.connect() as conn:
            result = conn.execute(text("SELECT 1"))
            print("✅ Conexão com banco OK!")
            return result.scalar()

    except SQLAlchemyError as e:
        print("❌ Erro na conexão com o banco:")
        print(e)
        return None


# ============================================
# EXECUTAR QUERY (UTILITÁRIO)
# ============================================

def execute_query(query: str):
    """
    Executa uma query SQL (INSERT, UPDATE, DELETE).
    """
    try:
        engine = get_engine()
        with engine.begin() as conn:
            conn.execute(text(query))
        print("✅ Query executada com sucesso!")

    except SQLAlchemyError as e:
        print("❌ Erro ao executar query:")
        print(e)


# ============================================
# LER DADOS (SELECT)
# ============================================

def fetch_data(query: str):
    """
    Executa SELECT e retorna um DataFrame.
    """
    import pandas as pd

    try:
        engine = get_engine()
        df = pd.read_sql(query, engine)
        return df

    except SQLAlchemyError as e:
        print("❌ Erro ao buscar dados:")
        print(e)
        return None


# ============================================
# EXECUÇÃO DIRETA (TESTE RÁPIDO)
# ============================================

if __name__ == "__main__":
    print("🔍 Testando conexão com banco...")
    test_connection()