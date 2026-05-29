"""
Módulo de pruebas unitarias.
Contiene pruebas para los módulos principales de la aplicación.
"""

import unittest
import sys
import os

# Agregar el directorio raíz al path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.validators import (
    validate_input, validate_email, validate_number,
    validate_url, validate_list, validate_dict_keys
)
from utils.helpers import format_size, merge_dicts, get_timestamp
from src.models import User, DataEntry
from src.services import TextAnalyzerService, DataProcessorService, UserService
from src.repositories import DataRepository, UserRepository


# ============================================================================
# PRUEBAS DE VALIDADORES
# ============================================================================

class TestValidators(unittest.TestCase):
    """Pruebas para el módulo de validadores."""
    
    def test_validate_input_valid(self):
        """Prueba validación de entrada válida."""
        self.assertTrue(validate_input("Hola Mundo"))
    
    def test_validate_input_invalid(self):
        """Prueba validación de entrada inválida."""
        self.assertFalse(validate_input(""))
    
    def test_validate_email_valid(self):
        """Prueba validación de email válido."""
        self.assertTrue(validate_email("usuario@example.com"))
    
    def test_validate_email_invalid(self):
        """Prueba validación de email inválido."""
        self.assertFalse(validate_email("invalid.email"))
    
    def test_validate_number_valid(self):
        """Prueba validación de número válido."""
        self.assertTrue(validate_number(50, 0, 100))
    
    def test_validate_number_invalid(self):
        """Prueba validación de número fuera de rango."""
        self.assertFalse(validate_number(150, 0, 100))
    
    def test_validate_url_valid(self):
        """Prueba validación de URL válida."""
        self.assertTrue(validate_url("https://www.example.com"))
    
    def test_validate_list_valid(self):
        """Prueba validación de lista válida."""
        self.assertTrue(validate_list([1, 2, 3], int))
    
    def test_validate_dict_keys_valid(self):
        """Prueba validación de claves en diccionario."""
        data = {'name': 'Juan', 'age': 25}
        self.assertTrue(validate_dict_keys(data, ['name', 'age']))


# ============================================================================
# PRUEBAS DE FUNCIONES AUXILIARES
# ============================================================================

class TestHelpers(unittest.TestCase):
    """Pruebas para el módulo de ayudantes."""
    
    def test_format_size_bytes(self):
        """Prueba formateo de tamaño en bytes."""
        result = format_size(1024)
        self.assertIn('KB', result)
    
    def test_merge_dicts(self):
        """Prueba fusión de diccionarios."""
        dict1 = {'a': 1, 'b': 2}
        dict2 = {'c': 3, 'd': 4}
        result = merge_dicts(dict1, dict2)
        self.assertEqual(len(result), 4)
        self.assertIn('a', result)
        self.assertIn('c', result)
    
    def test_get_timestamp(self):
        """Prueba obtención de timestamp."""
        timestamp = get_timestamp()
        self.assertIsNotNone(timestamp)
        self.assertIn('T', timestamp)  # Formato ISO


# ============================================================================
# PRUEBAS DE MODELOS
# ============================================================================

class TestUserModel(unittest.TestCase):
    """Pruebas para el modelo User."""
    
    def test_user_creation(self):
        """Prueba creación de usuario."""
        user = User(id=1, username="john_doe", email="john@example.com")
        self.assertEqual(user.id, 1)
        self.assertEqual(user.username, "john_doe")
        self.assertTrue(user.is_active)
    
    def test_user_invalid_username(self):
        """Prueba que username corto falla."""
        with self.assertRaises(ValueError):
            User(id=1, username="jo", email="john@example.com")
    
    def test_user_invalid_email(self):
        """Prueba que email inválido falla."""
        with self.assertRaises(ValueError):
            User(id=1, username="john_doe", email="invalid")
    
    def test_user_to_dict(self):
        """Prueba conversión a diccionario."""
        user = User(id=1, username="john_doe", email="john@example.com")
        user_dict = user.to_dict()
        self.assertEqual(user_dict['username'], "john_doe")
        self.assertIn('created_at', user_dict)
    
    def test_user_from_dict(self):
        """Prueba creación desde diccionario."""
        data = {
            'id': 2,
            'username': 'jane_doe',
            'email': 'jane@example.com',
            'is_active': True,
            'created_at': '2024-01-01T10:00:00',
            'metadata': {}
        }
        user = User.from_dict(data)
        self.assertEqual(user.username, 'jane_doe')


class TestDataEntryModel(unittest.TestCase):
    """Pruebas para el modelo DataEntry."""
    
    def test_entry_creation(self):
        """Prueba creación de entrada."""
        entry = DataEntry(id=1, content="Hola", entry_type="text", user_id=1)
        self.assertEqual(entry.id, 1)
        self.assertEqual(entry.entry_type, "text")
        self.assertFalse(entry.processed)
    
    def test_entry_invalid_type(self):
        """Prueba que tipo inválido falla."""
        with self.assertRaises(ValueError):
            DataEntry(id=1, content="test", entry_type="invalid", user_id=1)
    
    def test_entry_empty_content(self):
        """Prueba que contenido vacío falla."""
        with self.assertRaises(ValueError):
            DataEntry(id=1, content="", entry_type="text", user_id=1)
    
    def test_mark_as_processed(self):
        """Prueba marcar como procesada."""
        entry = DataEntry(id=1, content="Hola", entry_type="text", user_id=1)
        entry.mark_as_processed({'result': 'test'})
        self.assertTrue(entry.processed)
        self.assertIsNotNone(entry.result)


# ============================================================================
# PRUEBAS DE SERVICIOS
# ============================================================================

class TestTextAnalyzerService(unittest.TestCase):
    """Pruebas para TextAnalyzerService."""
    
    def setUp(self):
        """Configuración inicial para cada prueba."""
        self.service = TextAnalyzerService()
    
    def test_analyze_text(self):
        """Prueba análisis de texto."""
        result = self.service.analyze_text("Hola Mundo")
        self.assertEqual(result['length'], 10)
        self.assertEqual(result['words'], 2)
    
    def test_analyze_empty_text(self):
        """Prueba que texto vacío falla."""
        with self.assertRaises(ValueError):
            self.service.analyze_text("")
    
    def test_word_frequency(self):
        """Prueba cálculo de frecuencia de palabras."""
        result = self.service.analyze_text("hola hola mundo")
        frequency = result['word_frequency']
        self.assertEqual(frequency['hola'], 2)
    
    def test_get_text_statistics(self):
        """Prueba obtención de estadísticas."""
        result = self.service.get_text_statistics("Hola mundo")
        self.assertIn('average_word_length', result)
        self.assertIn('unique_words', result)
    
    def test_validate_text_format(self):
        """Prueba validación de formato de texto."""
        self.assertTrue(self.service.validate_text_format("usuario@example.com", "email"))
        self.assertFalse(self.service.validate_text_format("invalid", "email"))


class TestDataProcessorService(unittest.TestCase):
    """Pruebas para DataProcessorService."""
    
    def setUp(self):
        """Configuración inicial para cada prueba."""
        self.service = DataProcessorService()
    
    def test_process_text_entry(self):
        """Prueba procesamiento de entrada de texto."""
        entry = DataEntry(id=1, content="Hola", entry_type="text", user_id=1)
        result = self.service.process_entry(entry)
        self.assertEqual(result['length'], 4)
        self.assertTrue(entry.processed)
    
    def test_process_email_entry(self):
        """Prueba procesamiento de entrada de email."""
        entry = DataEntry(id=1, content="test@example.com", entry_type="email", user_id=1)
        result = self.service.process_entry(entry)
        self.assertEqual(result['local_part'], 'test')
    
    def test_process_number_entry(self):
        """Prueba procesamiento de entrada numérica."""
        entry = DataEntry(id=1, content="25", entry_type="number", user_id=1)
        result = self.service.process_entry(entry)
        self.assertEqual(result['value'], 25.0)
    
    def test_batch_process(self):
        """Prueba procesamiento en lote."""
        entries = [
            DataEntry(id=1, content="Hola", entry_type="text", user_id=1),
            DataEntry(id=2, content="test@example.com", entry_type="email", user_id=1),
        ]
        result = self.service.batch_process(entries)
        self.assertEqual(result['processed'], 2)


class TestUserService(unittest.TestCase):
    """Pruebas para UserService."""
    
    def setUp(self):
        """Configuración inicial para cada prueba."""
        self.service = UserService()
    
    def test_create_user(self):
        """Prueba creación de usuario."""
        user = self.service.create_user(1, "john_doe", "john@example.com")
        self.assertEqual(user.username, "john_doe")
    
    def test_get_user(self):
        """Prueba obtención de usuario."""
        user = self.service.create_user(1, "john_doe", "john@example.com")
        retrieved = self.service.get_user(1)
        self.assertEqual(retrieved.username, "john_doe")
    
    def test_get_all_users(self):
        """Prueba obtención de todos los usuarios."""
        self.service.create_user(1, "john_doe", "john@example.com")
        self.service.create_user(2, "jane_smith", "jane@example.com")
        users = self.service.get_all_users()
        self.assertEqual(len(users), 2)
    
    def test_deactivate_user(self):
        """Prueba desactivación de usuario."""
        self.service.create_user(1, "john_doe", "john@example.com")
        self.service.deactivate_user(1)
        user = self.service.get_user(1)
        self.assertFalse(user.is_active)


# ============================================================================
# PRUEBAS DE REPOSITORIOS
# ============================================================================

class TestDataRepository(unittest.TestCase):
    """Pruebas para DataRepository."""
    
    def setUp(self):
        """Configuración inicial para cada prueba."""
        self.repo = DataRepository()
    
    def test_save_entry(self):
        """Prueba guardado de entrada."""
        entry = DataEntry(id=None, content="test", entry_type="text", user_id=1)
        saved = self.repo.save(entry)
        self.assertIsNotNone(saved.id)
    
    def test_get_by_id(self):
        """Prueba obtención por ID."""
        entry = DataEntry(id=None, content="test", entry_type="text", user_id=1)
        saved = self.repo.save(entry)
        retrieved = self.repo.get_by_id(saved.id)
        self.assertEqual(retrieved.content, "test")
    
    def test_get_by_user_id(self):
        """Prueba obtención por usuario."""
        entry1 = DataEntry(id=None, content="test1", entry_type="text", user_id=1)
        entry2 = DataEntry(id=None, content="test2", entry_type="text", user_id=1)
        self.repo.save(entry1)
        self.repo.save(entry2)
        entries = self.repo.get_by_user_id(1)
        self.assertEqual(len(entries), 2)
    
    def test_get_by_type(self):
        """Prueba obtención por tipo."""
        entry1 = DataEntry(id=None, content="test", entry_type="text", user_id=1)
        entry2 = DataEntry(id=None, content="test@example.com", entry_type="email", user_id=1)
        self.repo.save(entry1)
        self.repo.save(entry2)
        text_entries = self.repo.get_by_type("text")
        self.assertEqual(len(text_entries), 1)
    
    def test_delete(self):
        """Prueba eliminación."""
        entry = DataEntry(id=None, content="test", entry_type="text", user_id=1)
        saved = self.repo.save(entry)
        deleted = self.repo.delete(saved.id)
        self.assertTrue(deleted)
        self.assertIsNone(self.repo.get_by_id(saved.id))


class TestUserRepository(unittest.TestCase):
    """Pruebas para UserRepository."""
    
    def setUp(self):
        """Configuración inicial para cada prueba."""
        self.repo = UserRepository()
    
    def test_save_user(self):
        """Prueba guardado de usuario."""
        user = User(id=None, username="john_doe", email="john@example.com")
        saved = self.repo.save(user)
        self.assertIsNotNone(saved.id)
    
    def test_get_by_username(self):
        """Prueba obtención por nombre."""
        user = User(id=None, username="john_doe", email="john@example.com")
        self.repo.save(user)
        retrieved = self.repo.get_by_username("john_doe")
        self.assertEqual(retrieved.email, "john@example.com")
    
    def test_get_active_users(self):
        """Prueba obtención de usuarios activos."""
        user1 = User(id=None, username="john_doe", email="john@example.com")
        user2 = User(id=None, username="jane_smith", email="jane@example.com", is_active=False)
        self.repo.save(user1)
        self.repo.save(user2)
        active = self.repo.get_active()
        self.assertEqual(len(active), 1)


# ============================================================================
# PRUEBAS DE INTEGRACIÓN
# ============================================================================

class TestIntegration(unittest.TestCase):
    """Pruebas de integración de componentes."""
    
    def test_full_workflow(self):
        """Prueba flujo completo: Model → Service → Repository."""
        # Crear modelo
        user = User(id=None, username="test_user", email="test@example.com")
        
        # Guardar en repositorio
        user_repo = UserRepository()
        saved_user = user_repo.save(user)
        
        # Recuperar y verificar
        retrieved = user_repo.get_by_id(saved_user.id)
        self.assertEqual(retrieved.username, "test_user")
    
    def test_data_processing_workflow(self):
        """Prueba flujo de procesamiento de datos."""
        # Crear entrada
        entry = DataEntry(id=None, content="Hola Mundo", entry_type="text", user_id=1)
        
        # Procesar
        processor = DataProcessorService()
        result = processor.process_entry(entry)
        
        # Guardar resultado
        data_repo = DataRepository()
        saved = data_repo.save(entry)
        
        # Verificar
        retrieved = data_repo.get_by_id(saved.id)
        self.assertTrue(retrieved.processed)


def run_tests():
    """Ejecuta todas las pruebas."""
    unittest.main(argv=[''], exit=False, verbosity=2)


if __name__ == '__main__':
    run_tests()
