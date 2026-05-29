"""
Módulo de modelo User.
Define la estructura de datos para un usuario.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class User:
    """
    Modelo que representa un usuario del sistema.
    
    Attributes:
        id (int): Identificador único del usuario
        username (str): Nombre de usuario único
        email (str): Correo electrónico del usuario
        is_active (bool): Estado activo/inactivo
        created_at (datetime): Fecha de creación
        metadata (dict): Información adicional del usuario
    """
    id: int
    username: str
    email: str
    is_active: bool = True
    created_at: datetime = field(default_factory=datetime.now)
    metadata: dict = field(default_factory=dict)
    
    def __post_init__(self):
        """Validar campos después de la inicialización."""
        if not self.username or len(self.username) < 3:
            raise ValueError("Username debe tener al menos 3 caracteres")
        
        if not self.email or '@' not in self.email:
            raise ValueError("Email debe ser válido")
    
    def to_dict(self) -> dict:
        """
        Convierte el usuario a diccionario.
        
        Returns:
            dict: Representación del usuario
        """
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat(),
            'metadata': self.metadata,
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'User':
        """
        Crea un usuario desde un diccionario.
        
        Args:
            data (dict): Datos del usuario
            
        Returns:
            User: Instancia de usuario
        """
        if isinstance(data.get('created_at'), str):
            data['created_at'] = datetime.fromisoformat(data['created_at'])
        
        return cls(**data)
    
    def __str__(self):
        return f"User(id={self.id}, username={self.username}, email={self.email})"


if __name__ == '__main__':
    # Ejemplo de uso
    user = User(
        id=1,
        username="john_doe",
        email="john@example.com",
        metadata={"role": "admin"}
    )
    print(user)
    print(user.to_dict())
