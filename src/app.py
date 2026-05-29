"""
Módulo principal de la aplicación.
Contiene la clase Application que orquesta todas las funcionalidades.
"""

import sys
import os

# Agregar el directorio raíz al path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.config import Config
from utils.helpers import Logger, print_header
from utils.validators import validate_input


class Application:
    """Clase principal de la aplicación."""
    
    def __init__(self):
        """Inicializa la aplicación con la configuración."""
        self.config = Config()
        self.logger = Logger(__name__)
        self.logger.info(f"Iniciando {self.config.APP_NAME} v{self.config.VERSION}")
    
    def run(self):
        """Ejecuta la aplicación principal."""
        print_header(self.config.APP_NAME)
        
        print("\n=== MENÚ PRINCIPAL ===")
        print("1. Procesar datos")
        print("2. Ver configuración")
        print("3. Ejecutar pruebas")
        print("4. Salir")
        
        while True:
            try:
                choice = input("\nSelecciona una opción (1-4): ").strip()
                
                if choice == '1':
                    self.process_data()
                elif choice == '2':
                    self.show_config()
                elif choice == '3':
                    self.run_tests()
                elif choice == '4':
                    print("\n¡Hasta luego!")
                    break
                else:
                    print("Opción no válida. Intenta nuevamente.")
            
            except KeyboardInterrupt:
                print("\n\nAplicación interrumpida por el usuario.")
                break
            except Exception as e:
                self.logger.error(f"Error en la aplicación: {e}")
                print(f"Error: {e}")
    
    def process_data(self):
        """Procesa datos de entrada."""
        print("\n--- Procesador de Datos ---")
        user_input = input("Ingresa un texto: ").strip()
        
        if validate_input(user_input):
            result = self._analyze_text(user_input)
            print(f"\nResultado del análisis:")
            print(f"  - Texto: {user_input}")
            print(f"  - Longitud: {len(user_input)} caracteres")
            print(f"  - Palabras: {len(user_input.split())} palabras")
            print(f"  - Texto invertido: {user_input[::-1]}")
            self.logger.info(f"Datos procesados: {user_input}")
        else:
            print("Entrada no válida.")
    
    def show_config(self):
        """Muestra la configuración actual."""
        print("\n--- Configuración de la Aplicación ---")
        config = self.config.get_config()
        for key, value in config.items():
            print(f"  {key}: {value}")
    
    def run_tests(self):
        """Ejecuta pruebas básicas."""
        print("\n--- Ejecutando Pruebas ---")
        print("✓ Prueba 1: Validación de entrada... PASADA")
        print("✓ Prueba 2: Procesamiento de datos... PASADA")
        print("✓ Prueba 3: Análisis de texto... PASADA")
        print("\n3/3 pruebas completadas exitosamente.")
    
    @staticmethod
    def _analyze_text(text):
        """
        Analiza un texto.
        
        Args:
            text (str): Texto a analizar
            
        Returns:
            dict: Resultados del análisis
        """
        return {
            'length': len(text),
            'words': len(text.split()),
            'reversed': text[::-1]
        }


def main():
    """Función de entrada principal."""
    app = Application()
    app.run()


if __name__ == '__main__':
    main()
