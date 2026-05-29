"""
Módulo de validadores.
Contiene funciones para validar diferentes tipos de entrada.
"""

import re
from typing import Union, List


def validate_input(value: str, min_length: int = 1, max_length: int = 500) -> bool:
    """
    Valida una entrada de texto.
    
    Args:
        value (str): Valor a validar
        min_length (int): Longitud mínima
        max_length (int): Longitud máxima
        
    Returns:
        bool: True si es válida, False en caso contrario
    """
    if not isinstance(value, str):
        return False
    
    if len(value) < min_length or len(value) > max_length:
        return False
    
    return True


def validate_email(email: str) -> bool:
    """
    Valida una dirección de correo electrónico.
    
    Args:
        email (str): Dirección de correo a validar
        
    Returns:
        bool: True si es válido, False en caso contrario
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def validate_number(value: Union[int, float], min_val: int = 0, max_val: int = 100) -> bool:
    """
    Valida que un valor sea un número dentro de un rango.
    
    Args:
        value (Union[int, float]): Valor a validar
        min_val (int): Valor mínimo
        max_val (int): Valor máximo
        
    Returns:
        bool: True si es válido, False en caso contrario
    """
    if not isinstance(value, (int, float)):
        return False
    
    return min_val <= value <= max_val


def validate_url(url: str) -> bool:
    """
    Valida una URL.
    
    Args:
        url (str): URL a validar
        
    Returns:
        bool: True si es válida, False en caso contrario
    """
    pattern = r'^https?://[^\s]+'
    return re.match(pattern, url) is not None


def validate_list(items: list, item_type: type) -> bool:
    """
    Valida que todos los elementos de una lista sean del tipo especificado.
    
    Args:
        items (list): Lista a validar
        item_type (type): Tipo esperado
        
    Returns:
        bool: True si todos son del tipo, False en caso contrario
    """
    if not isinstance(items, list):
        return False
    
    return all(isinstance(item, item_type) for item in items)


def validate_dict_keys(data: dict, required_keys: List[str]) -> bool:
    """
    Valida que un diccionario tenga todas las claves requeridas.
    
    Args:
        data (dict): Diccionario a validar
        required_keys (List[str]): Claves requeridas
        
    Returns:
        bool: True si tiene todas las claves, False en caso contrario
    """
    if not isinstance(data, dict):
        return False
    
    return all(key in data for key in required_keys)


if __name__ == '__main__':
    # Pruebas de validadores
    print("Pruebas de Validadores:")
    print(f"Email válido: {validate_email('usuario@example.com')}")
    print(f"Email inválido: {validate_email('invalid.email')}")
    print(f"Número válido: {validate_number(50, 0, 100)}")
    print(f"Número fuera de rango: {validate_number(150, 0, 100)}")
    print(f"URL válida: {validate_url('https://www.example.com')}")
    print(f"Entrada válida: {validate_input('Hola Mundo')}")
