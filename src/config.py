"""
Módulo de configuración de la aplicación.
Contiene todas las configuraciones globales y variables de entorno.
"""

import os
from configparser import ConfigParser


class Config:
    """Clase para manejar la configuración de la aplicación."""
    
    # Configuración por defecto
    DEBUG = True
    APP_NAME = "Python Main Application"
    VERSION = "2.0.0"
    
    # Rutas
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    DATA_DIR = os.path.join(BASE_DIR, 'data')
    LOGS_DIR = os.path.join(BASE_DIR, 'logs')
    
    # Base de datos
    DB_HOST = os.getenv('DB_HOST', 'localhost')
    DB_PORT = os.getenv('DB_PORT', 5432)
    DB_NAME = os.getenv('DB_NAME', 'python_main_db')
    
    # Logging
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    
    @classmethod
    def load_from_file(cls, config_file):
        """
        Carga configuración desde un archivo.
        
        Args:
            config_file (str): Ruta del archivo de configuración
        """
        config = ConfigParser()
        config.read(config_file)
        
        if 'app' in config:
            cls.DEBUG = config.getboolean('app', 'debug', fallback=True)
            cls.APP_NAME = config.get('app', 'name', fallback=cls.APP_NAME)
    
    @classmethod
    def get_config(cls):
        """Retorna la configuración como diccionario."""
        return {
            'app_name': cls.APP_NAME,
            'version': cls.VERSION,
            'debug': cls.DEBUG,
            'base_dir': cls.BASE_DIR,
            'data_dir': cls.DATA_DIR,
        }


if __name__ == '__main__':
    print("Configuración de la aplicación:")
    print(Config.get_config())
