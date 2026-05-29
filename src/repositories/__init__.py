"""
Paquete de repositorios.
Abstrae el acceso a datos (base de datos, APIs, etc).
"""

from .data_repository import DataRepository
from .user_repository import UserRepository

__all__ = ['DataRepository', 'UserRepository']
