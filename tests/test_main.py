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


class TestIntegration(unittest.TestCase):
    """Pruebas de integración."""
    
    def test_full_workflow(self):
        """Prueba flujo completo de la aplicación."""
        # Valida entrada
        self.assertTrue(validate_input("Test"))
        
        # Valida email
        self.assertTrue(validate_email("test@test.com"))
        
        # Fusiona diccionarios
        result = merge_dicts({'x': 1}, {'y': 2})
        self.assertEqual(result['x'], 1)
        self.assertEqual(result['y'], 2)


def run_tests():
    """Ejecuta todas las pruebas."""
    unittest.main(argv=[''], exit=False, verbosity=2)


if __name__ == '__main__':
    run_tests()
