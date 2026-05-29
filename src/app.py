"""
Módulo principal de la aplicación.
Contiene la clase Application que orquesta todas las funcionalidades.

Arquitectura:
- models/: Define estructuras de datos (User, DataEntry)
- services/: Contiene lógica de negocio (TextAnalyzerService, etc)
- repositories/: Abstrae acceso a datos
- app.py: Orquesta los servicios
"""

import sys
import os

# Agregar el directorio raíz al path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.config import Config
from src.models import User, DataEntry
from src.services import TextAnalyzerService, DataProcessorService, UserService
from src.repositories import DataRepository, UserRepository
from utils.helpers import Logger, print_header, print_section
from utils.validators import validate_input


class Application:
    """
    Clase principal de la aplicación.
    Orquesta los servicios y repositorios.
    """
    
    def __init__(self):
        """Inicializa la aplicación con configuración y servicios."""
        self.config = Config()
        self.logger = Logger(__name__)
        
        # Inicializar servicios
        self.text_analyzer = TextAnalyzerService()
        self.data_processor = DataProcessorService()
        self.user_service = UserService()
        
        # Inicializar repositorios
        self.data_repo = DataRepository()
        self.user_repo = UserRepository()
        
        # Usuario actual (simulado)
        self.current_user = None
        
        self.logger.info(f"Iniciando {self.config.APP_NAME} v{self.config.VERSION}")
    
    def run(self):
        """Ejecuta la aplicación principal."""
        print_header(self.config.APP_NAME)
        print("Arquitectura de capas: Models → Services → Repositories")
        
        print("\n=== MENÚ PRINCIPAL ===")
        print("1. Procesar datos (servicio de análisis)")
        print("2. Ver configuración")
        print("3. Gestionar usuarios (service)")
        print("4. Ver estadísticas")
        print("5. Ejecutar demostración completa")
        print("6. Salir")
        
        while True:
            try:
                choice = input("\nSelecciona una opción (1-6): ").strip()
                
                if choice == '1':
                    self.process_text()
                elif choice == '2':
                    self.show_config()
                elif choice == '3':
                    self.manage_users()
                elif choice == '4':
                    self.show_statistics()
                elif choice == '5':
                    self.demo_architecture()
                elif choice == '6':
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
    
    def process_text(self):
        """Procesa y analiza texto usando el servicio."""
        print_section("Procesador de Texto (usando TextAnalyzerService)")
        
        user_input = input("Ingresa un texto: ").strip()
        
        if validate_input(user_input):
            try:
                # Usar el servicio de análisis
                analysis = self.text_analyzer.get_text_statistics(user_input)
                
                print(f"\n✓ Análisis completado:")
                print(f"  - Longitud: {analysis['length']} caracteres")
                print(f"  - Palabras: {analysis['words']}")
                print(f"  - Oraciones: {analysis['sentences']}")
                print(f"  - Palabras únicas: {analysis['unique_words']}")
                print(f"  - Longitud promedio de palabra: {analysis['average_word_length']}")
                print(f"  - Diversidad léxica: {analysis['lexical_diversity']:.2f}")
                
                if analysis['word_frequency']:
                    print(f"\n  Top 3 palabras más frecuentes:")
                    for word, freq in list(analysis['word_frequency'].items())[:3]:
                        print(f"    - {word}: {freq} veces")
                
                self.logger.info(f"Texto procesado: {user_input}")
            except Exception as e:
                print(f"Error al procesar: {e}")
        else:
            print("Entrada no válida.")
    
    def manage_users(self):
        """Gestiona usuarios usando UserService."""
        print_section("Gestión de Usuarios (usando UserService)")
        
        while True:
            print("\n1. Crear usuario")
            print("2. Ver usuario")
            print("3. Listar usuarios")
            print("4. Activar/Desactivar usuario")
            print("5. Volver")
            
            choice = input("\nOpción: ").strip()
            
            if choice == '1':
                self._create_user_interactive()
            elif choice == '2':
                self._view_user_interactive()
            elif choice == '3':
                self._list_users()
            elif choice == '4':
                self._toggle_user_status()
            elif choice == '5':
                break
    
    def _create_user_interactive(self):
        """Crea un usuario interactivamente."""
        try:
            username = input("Nombre de usuario: ").strip()
            email = input("Email: ").strip()
            
            user = self.user_service.create_user(
                id=None,
                username=username,
                email=email,
                metadata={'source': 'interactive'}
            )
            
            # Guardar en repositorio
            self.user_repo.save(user)
            
            print(f"\n✓ Usuario creado: {user}")
        except ValueError as e:
            print(f"Error: {e}")
    
    def _view_user_interactive(self):
        """Visualiza un usuario."""
        user_id = int(input("ID del usuario: ").strip())
        user = self.user_repo.get_by_id(user_id)
        
        if user:
            print(f"\n{user.to_dict()}")
        else:
            print("Usuario no encontrado.")
    
    def _list_users(self):
        """Lista todos los usuarios."""
        users = self.user_repo.get_all()
        
        if not users:
            print("No hay usuarios registrados.")
            return
        
        print(f"\n✓ Total de usuarios: {len(users)}")
        for user in users:
            status = "✓ Activo" if user.is_active else "✗ Inactivo"
            print(f"  - {user.username} ({user.email}) - {status}")
    
    def _toggle_user_status(self):
        """Activa o desactiva un usuario."""
        user_id = int(input("ID del usuario: ").strip())
        user = self.user_repo.get_by_id(user_id)
        
        if user:
            new_status = not user.is_active
            self.user_repo.update(user_id, is_active=new_status)
            status_text = "activado" if new_status else "desactivado"
            print(f"\n✓ Usuario {status_text}.")
        else:
            print("Usuario no encontrado.")
    
    def show_config(self):
        """Muestra la configuración actual."""
        print_section("Configuración de la Aplicación")
        
        config = self.config.get_config()
        for key, value in config.items():
            print(f"  {key}: {value}")
    
    def show_statistics(self):
        """Muestra estadísticas del sistema."""
        print_section("Estadísticas del Sistema")
        
        user_stats = self.user_repo.get_statistics()
        data_stats = self.data_repo.get_statistics()
        
        print("\n📊 Usuarios:")
        for key, value in user_stats.items():
            print(f"  {key}: {value}")
        
        print("\n📊 Datos:")
        for key, value in data_stats.items():
            print(f"  {key}: {value}")
    
    def demo_architecture(self):
        """Demuestra la arquitectura completa."""
        print_section("Demostración de Arquitectura")
        
        print("\n1️⃣ Creando MODELOS (dataclasses)...")
        user = User(id=1, username="demo_user", email="demo@example.com")
        entry = DataEntry(
            id=1,
            content="Hola Arquitectura",
            entry_type="text",
            user_id=1
        )
        print(f"   ✓ Usuario creado: {user}")
        print(f"   ✓ Entrada creada: {entry}")
        
        print("\n2️⃣ Guardando en REPOSITORIOS...")
        self.user_repo.save(user)
        self.data_repo.save(entry)
        print(f"   ✓ Usuario guardado en repo")
        print(f"   ✓ Entrada guardada en repo")
        
        print("\n3️⃣ Usando SERVICIOS...")
        analysis = self.text_analyzer.analyze_text(entry.content)
        print(f"   ✓ Análisis realizado: {analysis['length']} caracteres")
        
        processed = self.data_processor.process_entry(entry)
        print(f"   ✓ Datos procesados: {processed}")
        
        print("\n4️⃣ Recuperando de REPOSITORIOS...")
        saved_user = self.user_repo.get_by_id(1)
        saved_entry = self.data_repo.get_by_id(1)
        print(f"   ✓ Usuario recuperado: {saved_user.username}")
        print(f"   ✓ Entrada recuperada: procesada={saved_entry.processed}")
        
        print("\n✨ Arquitectura demostrada correctamente!")


def main():
    """Función de entrada principal."""
    app = Application()
    app.run()


if __name__ == '__main__':
    main()
