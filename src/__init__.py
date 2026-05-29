"""
Paquete principal de la aplicación Python.
Este módulo inicializa el paquete y expone las funcionalidades principales.
"""

__version__ = "1.0.0"
__author__ = "Estudiante de Programación"

from .app import Application
from .config import Config

__all__ = ['Application', 'Config']
