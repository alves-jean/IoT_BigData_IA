import pandas as pd


# ============================================
# VALIDAÇÃO GERAL DO DATAFRAME (NOVA)
# ============================================

def validate_dataframe(df: pd.DataFrame):
    if df is None:
        raise ValueError("❌ DataFrame é None")

    if not isinstance(df, pd.DataFrame):
        raise TypeError("❌ Entrada não é um DataFrame")

    if df.empty:
        raise ValueError("❌ DataFrame está vazio")


# ============================================
# NORMALIZAÇÃO DE COLUNAS
# ============================================

def normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    print("🔤 Normalizando nomes das colunas...")

    validate_dataframe(df)

    df.columns = [col.strip().lower() for col in df.columns]

    column_mapping = {
        'room_id/id': 'device_id',
        'room_id': 'device_id',
        'device': 'device_id',
        'id': 'device_id',

        'noted_date': 'timestamp',
        'time': 'timestamp',
        'datetime': 'timestamp',

        'temp': 'temperature'
    }

    df = df.rename(columns=column_mapping)

    # 🔥 REMOVE COLUNAS DUPLICADAS
    df = df.loc[:, ~df.columns.duplicated()]

    print(f"📌 Colunas após ajuste: {list(df.columns)}")

    return df


# ============================================
# VALIDAÇÃO DE COLUNAS
# ============================================

def validate_columns(df: pd.DataFrame):
    required = ['device_id', 'temperature', 'timestamp']

    for col in required:
        if col not in df.columns:
            raise ValueError(f"❌ Coluna obrigatória não encontrada: {col}")


# ============================================
# PADRONIZAÇÃO DE DEVICE_ID
# ============================================

def normalize_device_id(df: pd.DataFrame) -> pd.DataFrame:
    print("🔧 Padronizando device_id...")

    if 'device_id' not in df.columns:
        raise ValueError("❌ device_id não encontrado")

    # garante que é Series
    if isinstance(df['device_id'], pd.DataFrame):
        df['device_id'] = df['device_id'].iloc[:, 0]

    df['device_id'] = (
        df['device_id']
        .astype(str)
        .str.strip()
        .str.replace(r'\s+', '', regex=True)
    )

    return df


# ============================================
# LIMPEZA DE DEVICE_ID
# ============================================

def clean_device_id(df: pd.DataFrame) -> pd.DataFrame:
    print("🧽 Limpando device_id...")

    if df['device_id'].isnull().all():
        raise ValueError("❌ Todos os device_id são nulos")

    df['device_id'] = df['device_id'].astype(str)

    # extrai apenas números
    df['device_id'] = df['device_id'].str.extract(r'(\d+)')

    # remove registros onde não conseguiu extrair número
    df = df.dropna(subset=['device_id'])

    df['device_id'] = 'Sensor ' + df['device_id']

    return df


# ============================================
# CONVERSÃO DE TIPOS
# ============================================

def convert_types(df: pd.DataFrame) -> pd.DataFrame:
    print("🔄 Convertendo tipos...")

    df['timestamp'] = pd.to_datetime(df['timestamp'], errors='coerce')
    df['temperature'] = pd.to_numeric(df['temperature'], errors='coerce')

    return df


# ============================================
# REMOVER NULOS
# ============================================

def remove_nulls(df: pd.DataFrame) -> pd.DataFrame:
    before = len(df)

    df = df.dropna(subset=['device_id', 'temperature', 'timestamp'])

    after = len(df)
    print(f"🔎 Nulos removidos: {before - after}")

    if df.empty:
        raise ValueError("❌ Todos os dados foram removidos após limpeza")

    return df


# ============================================
# REMOVER DUPLICADOS
# ============================================

def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    before = len(df)

    df = df.drop_duplicates(subset=['device_id', 'timestamp'])

    after = len(df)
    print(f"🔁 Duplicados removidos: {before - after}")

    return df


# ============================================
# VALIDAR TEMPERATURA
# ============================================

def validate_temperature(df: pd.DataFrame) -> pd.DataFrame:
    before = len(df)

    df = df[
        (df['temperature'] >= -50) &
        (df['temperature'] <= 150)
    ]

    after = len(df)
    print(f"🌡️ Registros inválidos removidos: {before - after}")

    if df.empty:
        raise ValueError("❌ Nenhum dado válido após filtro de temperatura")

    return df


# ============================================
# ENRIQUECIMENTO
# ============================================

def enrich_data(df: pd.DataFrame) -> pd.DataFrame:
    print("✨ Enriquecendo dados...")

    if not pd.api.types.is_datetime64_any_dtype(df['timestamp']):
        raise TypeError("❌ timestamp não está em formato datetime")

    df['hora'] = df['timestamp'].dt.hour
    df['data'] = df['timestamp'].dt.date
    df['dia_semana'] = df['timestamp'].dt.day_name()

    return df


# ============================================
# FILTRAR COLUNAS PARA O BANCO
# ============================================

def select_output_columns(df: pd.DataFrame) -> pd.DataFrame:
    required = ['device_id', 'temperature', 'timestamp']

    for col in required:
        if col not in df.columns:
            raise ValueError(f"❌ Coluna final ausente: {col}")

    return df[required]


# ============================================
# FUNÇÃO PRINCIPAL
# ============================================

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    print("🧹 Iniciando limpeza de dados...")

    validate_dataframe(df)

    df = df.copy()

    df = normalize_columns(df)
    validate_columns(df)

    df = normalize_device_id(df)
    df = clean_device_id(df)

    df = convert_types(df)

    df = remove_nulls(df)
    df = remove_duplicates(df)
    df = validate_temperature(df)

    df = enrich_data(df)

    df = select_output_columns(df)

    print(f"✅ Limpeza concluída: {len(df)} registros válidos")

    return df