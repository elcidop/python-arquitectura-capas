"""
Módulo de modelo DataEntry.
Define la estructura de datos para una entrada de datos.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Optional


@dataclass
class DataEntry:
    """
    Modelo que representa una entrada de datos en el sistema.
    
    Attributes:
        id (int): Identificador único
        content (str): Contenido/texto de la entrada
        entry_type (str): Tipo de entrada (text, number, email, url)
        user_id (int): ID del usuario que creó la entrada
        created_at (datetime): Fecha de creación
        processed (bool): Si fue procesada
        result (Any): Resultado del procesamiento
    """
    id: int
    content: str
    entry_type: str
    user_id: int
    created_at: datetime = field(default_factory=datetime.now)
    processed: bool = False
    result: Optional[Any] = None
    metadata: dict = field(default_factory=dict)
    
    def __post_init__(self):
        """Validar campos después de la inicialización."""
        valid_types = {'text', 'number', 'email', 'url'}
        if self.entry_type not in valid_types:
            raise ValueError(f"entry_type debe ser uno de {valid_types}")
        
        if not self.content or len(self.content.strip()) == 0:
            raise ValueError("content no puede estar vacío")
    
    def mark_as_processed(self, result: Any):
        """
        Marca la entrada como procesada con su resultado.
        
        Args:
            result (Any): Resultado del procesamiento
        """
        self.processed = True
        self.result = result
    
    def to_dict(self) -> dict:
        """
        Convierte la entrada a diccionario.
        
        Returns:
            dict: Representación de la entrada
        """
        return {
            'id': self.id,
            'content': self.content,
            'entry_type': self.entry_type,
            'user_id': self.user_id,
            'created_at': self.created_at.isoformat(),
            'processed': self.processed,
            'result': self.result,
            'metadata': self.metadata,
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'DataEntry':
        """
        Crea una entrada desde un diccionario.
        
        Args:
            data (dict): Datos de la entrada
            
        Returns:
            DataEntry: Instancia de entrada
        """
        if isinstance(data.get('created_at'), str):
            data['created_at'] = datetime.fromisoformat(data['created_at'])
        
        return cls(**data)
    
    def __str__(self):
        return (f"DataEntry(id={self.id}, type={self.entry_type}, "
                f"content={self.content[:30]}..., processed={self.processed})")


if __name__ == '__main__':
    # Ejemplo de uso
    entry = DataEntry(
        id=1,
        content="Hola Mundo",
        entry_type="text",
        user_id=1,
    )
    print(entry)
    
    entry.mark_as_processed({
        'length': len(entry.content),
        'words': len(entry.content.split()),
    })
    print(entry.to_dict())
