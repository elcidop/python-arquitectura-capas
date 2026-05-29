"""
Servicio de gestión de usuarios.
Contiene la lógica para gestionar usuarios del sistema.
"""

from typing import List, Optional, Dict, Any
from src.models import User
from utils.helpers import Logger


class UserService:
    """Servicio para gestionar usuarios."""
    
    def __init__(self):
        """Inicializa el servicio."""
        self.logger = Logger(__name__)
        self.users = {}  # Almacenamiento temporal
    
    def create_user(self, id: int, username: str, email: str, 
                   metadata: dict = None) -> User:
        """
        Crea un nuevo usuario.
        
        Args:
            id (int): ID del usuario
            username (str): Nombre de usuario
            email (str): Email del usuario
            metadata (dict): Metadata adicional
            
        Returns:
            User: Usuario creado
        """
        try:
            user = User(
                id=id,
                username=username,
                email=email,
                metadata=metadata or {}
            )
            self.users[id] = user
            self.logger.info(f"Usuario creado: {username}")
            return user
        except ValueError as e:
            self.logger.error(f"Error creando usuario: {e}")
            raise
    
    def get_user(self, user_id: int) -> Optional[User]:
        """
        Obtiene un usuario por ID.
        
        Args:
            user_id (int): ID del usuario
            
        Returns:
            Optional[User]: Usuario encontrado o None
        """
        return self.users.get(user_id)
    
    def get_user_by_username(self, username: str) -> Optional[User]:
        """
        Obtiene un usuario por nombre de usuario.
        
        Args:
            username (str): Nombre de usuario
            
        Returns:
            Optional[User]: Usuario encontrado o None
        """
        for user in self.users.values():
            if user.username == username:
                return user
        return None
    
    def get_all_users(self) -> List[User]:
        """
        Obtiene todos los usuarios.
        
        Returns:
            List[User]: Lista de usuarios
        """
        return list(self.users.values())
    
    def update_user(self, user_id: int, **kwargs) -> Optional[User]:
        """
        Actualiza un usuario.
        
        Args:
            user_id (int): ID del usuario
            **kwargs: Campos a actualizar
            
        Returns:
            Optional[User]: Usuario actualizado o None
        """
        user = self.get_user(user_id)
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
    
    def delete_user(self, user_id: int) -> bool:
        """
        Elimina un usuario.
        
        Args:
            user_id (int): ID del usuario
            
        Returns:
            bool: True si se eliminó, False si no existía
        """
        if user_id in self.users:
            del self.users[user_id]
            self.logger.info(f"Usuario {user_id} eliminado")
            return True
        
        self.logger.warning(f"Usuario {user_id} no encontrado para eliminar")
        return False
    
    def activate_user(self, user_id: int) -> bool:
        """
        Activa un usuario.
        
        Args:
            user_id (int): ID del usuario
            
        Returns:
            bool: True si se activó, False si no existía
        """
        user = self.get_user(user_id)
        if user:
            user.is_active = True
            self.logger.info(f"Usuario {user_id} activado")
            return True
        return False
    
    def deactivate_user(self, user_id: int) -> bool:
        """
        Desactiva un usuario.
        
        Args:
            user_id (int): ID del usuario
            
        Returns:
            bool: True si se desactivó, False si no existía
        """
        user = self.get_user(user_id)
        if user:
            user.is_active = False
            self.logger.info(f"Usuario {user_id} desactivado")
            return True
        return False
    
    def get_statistics(self) -> Dict[str, Any]:
        """
        Obtiene estadísticas de usuarios.
        
        Returns:
            Dict[str, Any]: Estadísticas
        """
        total = len(self.users)
        active = sum(1 for u in self.users.values() if u.is_active)
        
        return {
            'total_users': total,
            'active_users': active,
            'inactive_users': total - active,
        }


if __name__ == '__main__':
    service = UserService()
    
    # Crear usuarios
    user1 = service.create_user(1, "john_doe", "john@example.com")
    user2 = service.create_user(2, "jane_smith", "jane@example.com")
    
    print("Usuarios creados:")
    for user in service.get_all_users():
        print(f"  {user}")
    
    print(f"\nEstadísticas: {service.get_statistics()}")
