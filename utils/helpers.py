"""
Módulo de funciones auxiliares.
Contiene funciones genéricas reutilizables en toda la aplicación.
"""

import logging
from datetime import datetime


class Logger:
    """Clase para manejar el logging de la aplicación."""
    
    _loggers = {}
    
    def __init__(self, name):
        """
        Inicializa el logger.
        
        Args:
            name (str): Nombre del logger
        """
        if name not in self._loggers:
            logger = logging.getLogger(name)
            handler = logging.StreamHandler()
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
            logger.setLevel(logging.INFO)
            self._loggers[name] = logger
        
        self.logger = self._loggers[name]
    
    def info(self, message):
        """Registra un mensaje de información."""
        self.logger.info(message)
    
    def warning(self, message):
        """Registra un mensaje de advertencia."""
        self.logger.warning(message)
    
    def error(self, message):
        """Registra un mensaje de error."""
        self.logger.error(message)
    
    def debug(self, message):
        """Registra un mensaje de depuración."""
        self.logger.debug(message)


def print_header(title):
    """
    Imprime un encabezado formateado.
    
    Args:
        title (str): Título del encabezado
    """
    print("\n" + "=" * 50)
    print(f"  {title}")
    print("=" * 50)


def print_section(title):
    """
    Imprime un encabezado de sección.
    
    Args:
        title (str): Título de la sección
    """
    print(f"\n--- {title} ---")


def get_timestamp():
    """
    Obtiene la marca de tiempo actual.
    
    Returns:
        str: Marca de tiempo en formato ISO
    """
    return datetime.now().isoformat()


def format_size(size_bytes):
    """
    Formatea tamaño en bytes a formato legible.
    
    Args:
        size_bytes (int): Tamaño en bytes
        
    Returns:
        str: Tamaño formateado (KB, MB, GB)
    """
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024
    return f"{size_bytes:.2f} TB"


def merge_dicts(dict1, dict2):
    """
    Fusiona dos diccionarios.
    
    Args:
        dict1 (dict): Primer diccionario
        dict2 (dict): Segundo diccionario
        
    Returns:
        dict: Diccionario fusionado
    """
    result = dict1.copy()
    result.update(dict2)
    return result


if __name__ == '__main__':
    logger = Logger('test')
    logger.info("Sistema de logging funcionando correctamente")
    print_header("Sistema de Utilidades")
    print(f"Timestamp: {get_timestamp()}")
    print(f"Tamaño: {format_size(2097152)}")
