"""
Repositorio de datos.
Abstrae el acceso a entradas de datos (puede ser BD, archivo, API, etc).
"""

from typing import List, Optional, Dict, Any
from src.models import DataEntry
from utils.helpers import Logger


class DataRepository:
    """
    Repositorio para gestionar entradas de datos.
    Abstrae el acceso a datos, permitiendo cambiar la fuente sin afectar servicios.
    """
    
    def __init__(self):
        """Inicializa el repositorio."""
        self.logger = Logger(__name__)
        self._data_store = {}  # Simulación de base de datos
        self._next_id = 1
    
    def save(self, entry: DataEntry) -> DataEntry:
        """
        Guarda una entrada de datos.
        
        Args:
            entry (DataEntry): Entrada a guardar
            
        Returns:
            DataEntry: Entrada guardada
        """
        if entry.id is None or entry.id == 0:
            entry.id = self._next_id
            self._next_id += 1
        
        self._data_store[entry.id] = entry
        self.logger.info(f"Entrada {entry.id} guardada en repositorio")
        return entry
    
    def get_by_id(self, entry_id: int) -> Optional[DataEntry]:
        """
        Obtiene una entrada por ID.
        
        Args:
            entry_id (int): ID de la entrada
            
        Returns:
            Optional[DataEntry]: Entrada encontrada o None
        """
        return self._data_store.get(entry_id)
    
    def get_all(self) -> List[DataEntry]:
        """
        Obtiene todas las entradas.
        
        Returns:
            List[DataEntry]: Lista de entradas
        """
        return list(self._data_store.values())
    
    def get_by_user_id(self, user_id: int) -> List[DataEntry]:
        """
        Obtiene entradas de un usuario específico.
        
        Args:
            user_id (int): ID del usuario
            
        Returns:
            List[DataEntry]: Entradas del usuario
        """
        return [e for e in self._data_store.values() if e.user_id == user_id]
    
    def get_by_type(self, entry_type: str) -> List[DataEntry]:
        """
        Obtiene entradas de un tipo específico.
        
        Args:
            entry_type (str): Tipo de entrada
            
        Returns:
            List[DataEntry]: Entradas del tipo
        """
        return [e for e in self._data_store.values() if e.entry_type == entry_type]
    
    def get_processed(self) -> List[DataEntry]:
        """
        Obtiene todas las entradas procesadas.
        
        Returns:
            List[DataEntry]: Entradas procesadas
        """
        return [e for e in self._data_store.values() if e.processed]
    
    def get_unprocessed(self) -> List[DataEntry]:
        """
        Obtiene todas las entradas sin procesar.
        
        Returns:
            List[DataEntry]: Entradas sin procesar
        """
        return [e for e in self._data_store.values() if not e.processed]
    
    def update(self, entry_id: int, **kwargs) -> Optional[DataEntry]:
        """
        Actualiza una entrada.
        
        Args:
            entry_id (int): ID de la entrada
            **kwargs: Campos a actualizar
            
        Returns:
            Optional[DataEntry]: Entrada actualizada o None
        """
        entry = self.get_by_id(entry_id)
        if not entry:
            self.logger.warning(f"Entrada {entry_id} no encontrada")
            return None
        
        # Actualizar campos permitidos
        allowed_fields = {'content', 'processed', 'result', 'metadata'}
        for field, value in kwargs.items():
            if field in allowed_fields:
                setattr(entry, field, value)
        
        self.logger.info(f"Entrada {entry_id} actualizada")
        return entry
    
    def delete(self, entry_id: int) -> bool:
        """
        Elimina una entrada.
        
        Args:
            entry_id (int): ID de la entrada
            
        Returns:
            bool: True si se eliminó, False si no existía
        """
        if entry_id in self._data_store:
            del self._data_store[entry_id]
            self.logger.info(f"Entrada {entry_id} eliminada")
            return True
        
        self.logger.warning(f"Entrada {entry_id} no encontrada para eliminar")
        return False
    
    def clear(self):
        """Limpia todas las entradas (usado para testing)."""
        self._data_store.clear()
        self.logger.info("Repositorio limpiado")
    
    def count(self) -> int:
        """
        Cuenta el total de entradas.
        
        Returns:
            int: Número de entradas
        """
        return len(self._data_store)
    
    def get_statistics(self) -> Dict[str, Any]:
        """
        Obtiene estadísticas del repositorio.
        
        Returns:
            Dict[str, Any]: Estadísticas
        """
        all_entries = self.get_all()
        
        return {
            'total_entries': len(all_entries),
            'processed': len(self.get_processed()),
            'unprocessed': len(self.get_unprocessed()),
            'by_type': self._count_by_type(all_entries),
            'by_user': self._count_by_user(all_entries),
        }
    
    def _count_by_type(self, entries: List[DataEntry]) -> Dict[str, int]:
        """Cuenta entradas por tipo."""
        counts = {}
        for entry in entries:
            counts[entry.entry_type] = counts.get(entry.entry_type, 0) + 1
        return counts
    
    def _count_by_user(self, entries: List[DataEntry]) -> Dict[int, int]:
        """Cuenta entradas por usuario."""
        counts = {}
        for entry in entries:
            counts[entry.user_id] = counts.get(entry.user_id, 0) + 1
        return counts


if __name__ == '__main__':
    from src.models import DataEntry
    
    repo = DataRepository()
    
    # Guardar entradas
    entry1 = DataEntry(id=None, content="Hola", entry_type="text", user_id=1)
    entry2 = DataEntry(id=None, content="user@example.com", entry_type="email", user_id=1)
    
    repo.save(entry1)
    repo.save(entry2)
    
    print(f"Total entradas: {repo.count()}")
    print(f"Estadísticas: {repo.get_statistics()}")
