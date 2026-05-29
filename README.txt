# Estructura del Proyecto Python Main

## Descripción General
Python Main es una aplicación educativa desarrollada como proyecto de aprendizaje en programación Python. Demuestra las mejores prácticas de estructura de proyectos Python profesionales, incluyendo modularización, validación, manejo de errores y pruebas unitarias.

## 📁 Estructura de Carpetas

```
python-main/
├── src/                          # Código fuente principal
│   ├── __init__.py              # Inicializador del paquete
│   ├── app.py                   # Aplicación principal
│   ├── config.py                # Configuración centralizada
│   └── main.py                  # Punto de entrada
│
├── utils/                        # Funciones y utilidades reutilizables
│   ├── __init__.py              # Inicializador
│   ├── helpers.py               # Funciones auxiliares (Logger, formateo)
│   └── validators.py            # Funciones de validación de datos
│
├── tests/                        # Pruebas unitarias
│   ├── __init__.py              # Inicializador
│   └── test_main.py             # Suite de pruebas
│
├── data/                         # Directorio para datos de entrada/salida
│   └── (archivos de datos)
│
├── docs/                         # Documentación del proyecto
│   └── (archivos de documentación)
│
├── main.py                       # Script ejecutable principal
├── config.ini                    # Archivo de configuración
├── requirements.txt              # Dependencias del proyecto
├── setup.py                      # Configuración del paquete
├── README.txt                    # Este archivo
└── .gitignore                    # Archivos a ignorar en Git


## 🎯 Componentes Principales

### 1. Módulo src/
**app.py**: Clase Application que orquesta toda la lógica
- Menú principal interactivo
- Procesamiento de datos
- Visualización de configuración
- Sistema de pruebas integradas

**config.py**: Clase Config para gestionar configuración
- Parámetros de aplicación
- Rutas de directorios
- Configuración de base de datos
- Carga de archivos de configuración

**__init__.py**: Expone las interfaces públicas del paquete

### 2. Módulo utils/
**helpers.py**: Funciones auxiliares
- Logger: Sistema de logging centralizado
- print_header(): Imprime encabezados formateados
- print_section(): Imprime títulos de secciones
- get_timestamp(): Obtiene marca de tiempo ISO
- format_size(): Formatea tamaños (B, KB, MB, GB)
- merge_dicts(): Fusiona diccionarios

**validators.py**: Validadores de datos
- validate_input(): Valida texto con rango de longitud
- validate_email(): Valida direcciones de correo
- validate_number(): Valida números en rango
- validate_url(): Valida URLs
- validate_list(): Valida tipo de elementos en lista
- validate_dict_keys(): Valida claves en diccionario

### 3. Módulo tests/
**test_main.py**: Suite de pruebas unitarias
- TestValidators: Pruebas del módulo validators
- TestHelpers: Pruebas del módulo helpers
- TestIntegration: Pruebas de integración
- Ejecutar con: python -m pytest tests/


## 🚀 Cómo Usar

### Instalación Inicial
```
pip install -r requirements.txt
```

### Ejecutar la Aplicación
```
python main.py
```

### Ejecutar Pruebas
```
python -m pytest tests/test_main.py -v
```

O con cobertura de código:
```
python -m pytest tests/test_main.py --cov=src --cov=utils
```

### Instalar como Paquete
```
python setup.py install
```


## 📚 Lecciones de Programación Incluidas

1. **Modularización**: Código dividido en módulos reutilizables
2. **Programación Orientada a Objetos**: Uso de clases y herencia
3. **Validación de Datos**: Funciones de validación robustas
4. **Manejo de Errores**: Try-except y logging de errores
5. **Pruebas Unitarias**: Suite completa con unittest
6. **Configuración**: Gestión centralizada de configuración
7. **Documentación**: Docstrings en cada función
8. **Logging**: Sistema centralizado de registros


## 🔧 Configuración

El archivo `config.ini` contiene:
- Parámetros de aplicación (nombre, versión, debug)
- Configuración de base de datos
- Niveles de logging
- Rutas de directorios

Las variables de entorno anularán los valores por defecto.


## 📦 Dependencias Principales

- **requests**: Para solicitudes HTTP (opcional)
- **pytest**: Para ejecución de pruebas
- **python-dotenv**: Para cargar variables de entorno
- **PyYAML**: Para manejo de archivos YAML


## 🧪 Funcionalidades Principales

### 1. Procesamiento de Datos
- Acepta entrada del usuario
- Valida la entrada
- Analiza el texto (longitud, palabras, inversión)
- Registra las operaciones

### 2. Visualización de Configuración
- Muestra todos los parámetros actuales
- Obtiene valores de variables de entorno
- Muestra rutas de directorios

### 3. Sistema de Pruebas Integrado
- Pruebas básicas de validadores
- Pruebas de funciones auxiliares
- Pruebas de integración
- Visualización de resultados


## 🎓 Para Estudiantes

Este proyecto es un excelente punto de partida para aprender:
- Cómo estructurar un proyecto Python profesional
- Mejores prácticas de codificación
- Importancia de la validación de datos
- Uso de pruebas unitarias
- Gestión de configuración
- Documentación de código


## 📝 Próximas Mejoras Sugeridas

1. Implementar conexión a base de datos real
2. Agregar API REST con Flask
3. Implementar caché de resultados
4. Agregar más tipos de validadores
5. Crear interfaz gráfica (GUI)
6. Implementar sistema de permisos
7. Agregar logging a archivos
8. Crear documentación con Sphinx


## 🤝 Contribuciones

Para contribuir:
1. Fork del proyecto
2. Crear rama para la característica
3. Commit de cambios
4. Push a la rama
5. Abrir Pull Request


## 📄 Licencia

MIT License - Libre para usar en proyectos personales y educativos


## 👤 Autor

Estudiante de Programación Python
Version: 1.0.0
Creado: 2024-2025


## 📞 Soporte

Para preguntas o problemas, consulta la documentación en la carpeta docs/
o revisa el código fuente con comentarios detallados.


---

¡Feliz codificación! 🐍✨
