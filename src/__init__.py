"""
Paquete principal de la aplicación Python.
Este módulo inicializa el paquete y expone las funcionalidades principales.

Arquitectura de capas:
- models/: Definiciones de estructura de datos (dataclasses)
- services/: Lógica de negocio (análisis, procesamiento, gestión)
- repositories/: Acceso a datos (abstracción de BD, APIs, etc)
- app.py: Aplicación principal (orquestación)
"""

__version__ = "2.0.0"
__author__ = "Estudiante de Programación"

from .app import Application
from .config import Config
from .models import User, DataEntry
from .services import TextAnalyzerService, DataProcessorService, UserService
from .repositories import DataRepository, UserRepository

__all__ = [
    'Application',
    'Config',
    'User',
    'DataEntry',
    'TextAnalyzerService',
    'DataProcessorService',
    'UserService',
    'DataRepository',
    'UserRepository',
]
