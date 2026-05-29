"""
Servicio de análisis de texto.
Contiene la lógica de análisis y procesamiento de texto.
"""

from typing import Dict, Any
from utils.helpers import Logger


class TextAnalyzerService:
    """Servicio para analizar y procesar texto."""
    
    def __init__(self):
        """Inicializa el servicio."""
        self.logger = Logger(__name__)
    
    def analyze_text(self, text: str) -> Dict[str, Any]:
        """
        Analiza un texto y retorna estadísticas.
        
        Args:
            text (str): Texto a analizar
            
        Returns:
            Dict[str, Any]: Análisis del texto con:
                - length: longitud total
                - words: número de palabras
                - sentences: número de oraciones
                - reversed: texto invertido
                - uppercase: versión en mayúsculas
                - word_frequency: frecuencia de palabras
        """
        if not text or len(text.strip()) == 0:
            self.logger.warning("Intento de analizar texto vacío")
            raise ValueError("El texto no puede estar vacío")
        
        text = text.strip()
        
        analysis = {
            'length': len(text),
            'words': len(text.split()),
            'sentences': len(text.split('.')),
            'reversed': text[::-1],
            'uppercase': text.upper(),
            'lowercase': text.lower(),
            'word_frequency': self._calculate_word_frequency(text),
            'character_count': self._count_characters(text),
        }
        
        self.logger.info(f"Texto analizado: {len(text)} caracteres")
        return analysis
    
    def _calculate_word_frequency(self, text: str) -> Dict[str, int]:
        """
        Calcula la frecuencia de palabras.
        
        Args:
            text (str): Texto a analizar
            
        Returns:
            Dict[str, int]: Frecuencia de cada palabra
        """
        words = text.lower().split()
        frequency = {}
        
        for word in words:
            # Limpiar puntuación
            word_clean = ''.join(c for c in word if c.isalnum())
            if word_clean:
                frequency[word_clean] = frequency.get(word_clean, 0) + 1
        
        return dict(sorted(frequency.items(), key=lambda x: x[1], reverse=True))
    
    def _count_characters(self, text: str) -> Dict[str, int]:
        """
        Cuenta diferentes tipos de caracteres.
        
        Args:
            text (str): Texto a analizar
            
        Returns:
            Dict[str, int]: Conteo de caracteres por tipo
        """
        return {
            'letters': sum(1 for c in text if c.isalpha()),
            'digits': sum(1 for c in text if c.isdigit()),
            'spaces': sum(1 for c in text if c.isspace()),
            'special': sum(1 for c in text if not c.isalnum() and not c.isspace()),
        }
    
    def validate_text_format(self, text: str, text_type: str) -> bool:
        """
        Valida que el texto sea del tipo especificado.
        
        Args:
            text (str): Texto a validar
            text_type (str): Tipo esperado (text, email, url, number)
            
        Returns:
            bool: True si es válido, False si no
        """
        from utils.validators import (
            validate_input, validate_email, 
            validate_url, validate_number
        )
        
        validators = {
            'text': validate_input,
            'email': validate_email,
            'url': validate_url,
            'number': lambda x: validate_number(float(x)),
        }
        
        validator = validators.get(text_type, validate_input)
        
        try:
            return validator(text)
        except (ValueError, TypeError):
            return False
    
    def get_text_statistics(self, text: str) -> Dict[str, Any]:
        """
        Obtiene estadísticas detalladas del texto.
        
        Args:
            text (str): Texto a analizar
            
        Returns:
            Dict[str, Any]: Estadísticas del texto
        """
        analysis = self.analyze_text(text)
        
        words = text.split()
        avg_word_length = (
            sum(len(w) for w in words) / len(words) 
            if words else 0
        )
        
        return {
            **analysis,
            'average_word_length': round(avg_word_length, 2),
            'unique_words': len(set(w.lower() for w in words)),
            'lexical_diversity': len(set(w.lower() for w in words)) / len(words) if words else 0,
        }


if __name__ == '__main__':
    service = TextAnalyzerService()
    
    text = "Hola mundo. Este es un ejemplo de análisis de texto."
    result = service.get_text_statistics(text)
    
    print("Análisis de Texto:")
    for key, value in result.items():
        print(f"  {key}: {value}")
