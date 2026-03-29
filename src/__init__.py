"""
Pacote principal do projeto IoT Pipeline.

Este módulo facilita a importação dos principais componentes do sistema:
- Pipeline de dados
- Conexão com banco
- Transformações
"""

# Importações principais para facilitar uso externo
from .pipeline import run_pipeline
from .database import get_engine
from .transform import clean_data

# Versão do pacote
__version__ = "1.0.0"

# Definição do que será exportado ao usar "from src import *"
__all__ = [
    "run_pipeline",
    "get_engine",
    "clean_data"
]