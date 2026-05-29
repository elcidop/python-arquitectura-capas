"""
Servicio de procesamiento de datos.
Contiene la lógica para procesar y gestionar datos.
"""

from typing import List, Dict, Any
from src.models import DataEntry
from utils.helpers import Logger


class DataProcessorService:
    """Servicio para procesar datos del sistema."""
    
    def __init__(self):
        """Inicializa el servicio."""
        self.logger = Logger(__name__)
        self.processed_entries = []
    
    def process_entry(self, entry: DataEntry) -> Dict[str, Any]:
        """
        Procesa una entrada de datos.
        
        Args:
            entry (DataEntry): Entrada a procesar
            
        Returns:
            Dict[str, Any]: Resultado del procesamiento
        """
        self.logger.info(f"Procesando entrada {entry.id}: {entry.entry_type}")
        
        if entry.processed:
            self.logger.warning(f"Entrada {entry.id} ya fue procesada")
            return entry.result
        
        # Procesar según el tipo
        if entry.entry_type == 'text':
            result = self._process_text(entry.content)
        elif entry.entry_type == 'email':
            result = self._process_email(entry.content)
        elif entry.entry_type == 'url':
            result = self._process_url(entry.content)
        elif entry.entry_type == 'number':
            result = self._process_number(entry.content)
        else:
            result = {'error': 'Tipo no soportado'}
        
        entry.mark_as_processed(result)
        self.processed_entries.append(entry)
        
        self.logger.info(f"Entrada {entry.id} procesada exitosamente")
        return result
    
    def _process_text(self, text: str) -> Dict[str, Any]:
        """Procesa texto."""
        return {
            'length': len(text),
            'words': len(text.split()),
            'reversed': text[::-1],
            'uppercase': text.upper(),
        }
    
    def _process_email(self, email: str) -> Dict[str, Any]:
        """Procesa email."""
        parts = email.split('@')
        return {
            'local_part': parts[0] if len(parts) > 0 else '',
            'domain': parts[1] if len(parts) > 1 else '',
            'valid': '@' in email and '.' in email,
        }
    
    def _process_url(self, url: str) -> Dict[str, Any]:
        """Procesa URL."""
        return {
            'protocol': url.split('://')[0] if '://' in url else '',
            'domain': url.split('/')[2] if '://' in url else '',
            'is_https': url.startswith('https://'),
        }
    
    def _process_number(self, number_str: str) -> Dict[str, Any]:
        """Procesa número."""
        try:
            num = float(number_str)
            return {
                'value': num,
                'is_integer': num.is_integer(),
                'is_positive': num > 0,
                'square': num ** 2,
                'square_root': num ** 0.5 if num >= 0 else None,
            }
        except ValueError:
            return {'error': 'No es un número válido'}
    
    def batch_process(self, entries: List[DataEntry]) -> Dict[str, Any]:
        """
        Procesa múltiples entradas.
        
        Args:
            entries (List[DataEntry]): Entradas a procesar
            
        Returns:
            Dict[str, Any]: Resultado del procesamiento en lote
        """
        results = {
            'total': len(entries),
            'processed': 0,
            'errors': 0,
            'details': []
        }
        
        for entry in entries:
            try:
                result = self.process_entry(entry)
                results['processed'] += 1
                results['details'].append({
                    'id': entry.id,
                    'status': 'success',
                    'result': result
                })
            except Exception as e:
                results['errors'] += 1
                results['details'].append({
                    'id': entry.id,
                    'status': 'error',
                    'error': str(e)
                })
                self.logger.error(f"Error procesando entrada {entry.id}: {e}")
        
        return results
    
    def get_statistics(self) -> Dict[str, Any]:
        """
        Obtiene estadísticas del procesamiento.
        
        Returns:
            Dict[str, Any]: Estadísticas
        """
        return {
            'total_processed': len(self.processed_entries),
            'by_type': self._count_by_type(),
            'by_user': self._count_by_user(),
        }
    
    def _count_by_type(self) -> Dict[str, int]:
        """Cuenta entradas por tipo."""
        counts = {}
        for entry in self.processed_entries:
            counts[entry.entry_type] = counts.get(entry.entry_type, 0) + 1
        return counts
    
    def _count_by_user(self) -> Dict[int, int]:
        """Cuenta entradas por usuario."""
        counts = {}
        for entry in self.processed_entries:
            counts[entry.user_id] = counts.get(entry.user_id, 0) + 1
        return counts


if __name__ == '__main__':
    from src.models import DataEntry
    
    service = DataProcessorService()
    
    entry = DataEntry(
        id=1,
        content="Hola Mundo",
        entry_type="text",
        user_id=1
    )
    
    result = service.process_entry(entry)
    print(f"Resultado: {result}")
    print(f"Estadísticas: {service.get_statistics()}")
