"""
Repositorio de usuarios.
Abstrae el acceso a usuarios (puede ser BD, archivo, API, etc).
"""

from typing import List, Optional, Dict, Any
from src.models import User
from utils.helpers import Logger


class UserRepository:
    """
    Repositorio para gestionar usuarios.
    Abstrae el acceso a datos de usuarios.
    """
    
    def __init__(self):
        """Inicializa el repositorio."""
        self.logger = Logger(__name__)
        self._user_store = {}  # Simulación de base de datos
        self._next_id = 1
    
    def save(self, user: User) -> User:
        """
        Guarda un usuario.
        
        Args:
            user (User): Usuario a guardar
            
        Returns:
            User: Usuario guardado
        """
        if user.id is None or user.id == 0:
            user.id = self._next_id
            self._next_id += 1
        
        self._user_store[user.id] = user
        self.logger.info(f"Usuario {user.id} guardado en repositorio")
        return user
    
    def get_by_id(self, user_id: int) -> Optional[User]:
        """
        Obtiene un usuario por ID.
        
        Args:
            user_id (int): ID del usuario
            
        Returns:
            Optional[User]: Usuario encontrado o None
        """
        return self._user_store.get(user_id)
    
    def get_by_username(self, username: str) -> Optional[User]:
        """
        Obtiene un usuario por nombre de usuario.
        
        Args:
            username (str): Nombre de usuario
            
        Returns:
            Optional[User]: Usuario encontrado o None
        """
        for user in self._user_store.values():
            if user.username == username:
                return user
        return None
    
    def get_by_email(self, email: str) -> Optional[User]:
        """
        Obtiene un usuario por email.
        
        Args:
            email (str): Email del usuario
            
        Returns:
            Optional[User]: Usuario encontrado o None
        """
        for user in self._user_store.values():
            if user.email == email:
                return user
        return None
    
    def get_all(self) -> List[User]:
        """
        Obtiene todos los usuarios.
        
        Returns:
            List[User]: Lista de usuarios
        """
        return list(self._user_store.values())
    
    def get_active(self) -> List[User]:
        """
        Obtiene todos los usuarios activos.
        
        Returns:
            List[User]: Lista de usuarios activos
        """
        return [u for u in self._user_store.values() if u.is_active]
    
    def get_inactive(self) -> List[User]:
        """
        Obtiene todos los usuarios inactivos.
        
        Returns:
            List[User]: Lista de usuarios inactivos
        """
        return [u for u in self._user_store.values() if not u.is_active]
    
    def update(self, user_id: int, **kwargs) -> Optional[User]:
        """
        Actualiza un usuario.
        
        Args:
            user_id (int): ID del usuario
            **kwargs: Campos a actualizar
            
        Returns:
            Optional[User]: Usuario actualizado o None
        """
        user = self.get_by_id(user_id)
        if not user:
            self.logger.warning(f"Usuario {user_id} no encontrado")
            return None
        
        # Actualizar campos permitidos
        allowed_fields = {'email', 'is_active', 'metadata'}
        for field, value in kwargs.items():
            if field in allowed_fields:
                setattr(user, field, value)
        
        self.logger.info(f"Usuario {user_id} actualizado")
        return user
    
    def delete(self, user_id: int) -> bool:
        """
        Elimina un usuario.
        
        Args:
            user_id (int): ID del usuario
            
        Returns:
            bool: True si se eliminó, False si no existía
        """
        if user_id in self._user_store:
            del self._user_store[user_id]
            self.logger.info(f"Usuario {user_id} eliminado")
            return True
        
        self.logger.warning(f"Usuario {user_id} no encontrado para eliminar")
        return False
    
    def exists(self, user_id: int) -> bool:
        """
        Verifica si un usuario existe.
        
        Args:
            user_id (int): ID del usuario
            
        Returns:
            bool: True si existe, False si no
        """
        return user_id in self._user_store
    
    def count(self) -> int:
        """
        Cuenta el total de usuarios.
        
        Returns:
            int: Número de usuarios
        """
        return len(self._user_store)
    
    def clear(self):
        """Limpia todos los usuarios (usado para testing)."""
        self._user_store.clear()
        self.logger.info("Repositorio de usuarios limpiado")
    
    def get_statistics(self) -> Dict[str, Any]:
        """
        Obtiene estadísticas del repositorio.
        
        Returns:
            Dict[str, Any]: Estadísticas
        """
        total = len(self._user_store)
        active = len(self.get_active())
        
        return {
            'total_users': total,
            'active_users': active,
            'inactive_users': total - active,
        }


if __name__ == '__main__':
    from src.models import User
    
    repo = UserRepository()
    
    # Guardar usuarios
    user1 = User(id=None, username="john_doe", email="john@example.com")
    user2 = User(id=None, username="jane_smith", email="jane@example.com")
    
    repo.save(user1)
    repo.save(user2)
    
    print(f"Total usuarios: {repo.count()}")
    print(f"Estadísticas: {repo.get_statistics()}")
