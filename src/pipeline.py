"""
Pipeline de dados IoT

Responsável por:
- Ler dados CSV
- Limpar e transformar dados
- Inserir no PostgreSQL
- Executar scripts SQL (tabelas e views)
"""

import os
import pandas as pd
from sqlalchemy import text
from src.database import get_engine
from src.transform import clean_data


# ============================================
# CONFIGURAÇÕES
# ============================================

DATA_PATH = os.getenv(
    "DATA_PATH",
    os.path.join("data", "raw", "temperature_readings.csv")
)

SQL_CREATE_TABLES = os.path.join("sql", "create_tables.sql")
SQL_VIEWS = os.path.join("sql", "views.sql")


# ============================================
# FUNÇÕES AUXILIARES
# ============================================

def load_csv(path: str) -> pd.DataFrame:
    print(f"📥 Carregando dados de: {path}")
    df = pd.read_csv(path)
    print(f"✅ {len(df)} registros carregados")
    return df


def run_sql_script(engine, file_path: str):
    """
    Executa um arquivo SQL completo.
    """
    print(f"📜 Executando script: {file_path}")

    if not os.path.exists(file_path):
        print(f"⚠️ Arquivo não encontrado: {file_path}")
        return

    with open(file_path, "r", encoding="utf-8") as file:
        sql = file.read()

    with engine.begin() as conn:
        conn.execute(text(sql))

    print("✅ Script executado com sucesso!")

def insert_devices(df, engine):
    print("📡 Inserindo dispositivos...")

    devices = df[['device_id']].drop_duplicates()

    with engine.begin() as conn:  # 🔥 garante commit automático
        for device in devices['device_id']:
            conn.execute(text("""
                INSERT INTO devices (device_id, location, description)
                VALUES (:device_id, 'Unknown', 'Auto-generated')
                ON CONFLICT (device_id) DO NOTHING;
            """), {"device_id": device})

    print(f"✅ {len(devices)} dispositivos garantidos no banco!")


def debug_devices(engine):
    from sqlalchemy import text
    with engine.connect() as conn:
        result = conn.execute(text("SELECT COUNT(*) FROM devices"))
        print(f"📊 Devices no banco: {result.scalar()}")


def insert_data(df: pd.DataFrame, engine):
    print("📤 Inserindo dados no banco...")

    # 🔥 garantir colunas únicas
    df = df.loc[:, ~df.columns.duplicated()]

    # 🔥 selecionar apenas colunas corretas
    df = df[['device_id', 'temperature', 'timestamp']]

    print(f"📌 Colunas finais para inserção: {df.columns.tolist()}")

    df.to_sql(
        "temperature_readings",
        engine,
        if_exists="append",
        index=False
    )

    print("✅ Dados inseridos com sucesso!")


# ============================================
# PIPELINE PRINCIPAL
# ============================================

def run_pipeline():
    print("🚀 Iniciando pipeline IoT...")

    # 1. Conectar ao banco
    engine = get_engine()

    # 2. Criar tabelas
    run_sql_script(engine, SQL_CREATE_TABLES)

    # 3. Carregar CSV
    df = load_csv(DATA_PATH)

    # 4. Limpar dados
    df = clean_data(df)

    # 🔥 5. INSERIR DISPOSITIVOS (AQUI!)
    insert_devices(df, engine)

    debug_devices(engine)

    # 6. Inserir leituras
    insert_data(df, engine)

    # 7. Criar views
    run_sql_script(engine, SQL_VIEWS)

    print("🎉 Pipeline finalizado com sucesso!")


# ============================================
# EXECUÇÃO DIRETA
# ============================================

if __name__ == "__main__":
    run_pipeline()