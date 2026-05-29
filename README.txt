PYTHON MAIN - PROYECTO EDUCATIVO
================================

Actualización: Arquitectura por Capas
------------------------------------
Este proyecto fue reorganizado para utilizar una arquitectura por capas.
La aplicación ahora separa claramente:
- Modelos de dominio (`src/models/`)
- Lógica de negocio y procesamiento (`src/services/`)
- Acceso a datos y repositorios (`src/repositories/`)
- Orquestación principal en `src/app.py`

Qué se hizo
-----------
- Se crearon modelos `User` y `DataEntry` en `src/models/`.
- Se implementaron servicios en `src/services/` para análisis, procesamiento y gestión de usuarios.
- Se agregó persistencia en memoria con `src/repositories/`.
- `src/app.py` ahora orquesta las capas sin contener la lógica de negocio completa.
- `src/__init__.py` expone los componentes principales y actualiza la versión a 2.0.0.
- Se agregó documentación de arquitectura en `docs/ARCHITECTURE.txt`.

Estructura de carpetas
----------------------
python-main/
├── src/
│   ├── models/
│   │   ├── user.py
│   │   └── data_entry.py
│   ├── services/
│   │   ├── text_analyzer.py
│   │   ├── data_processor.py
│   │   └── user_service.py
│   ├── repositories/
│   │   ├── data_repository.py
│   │   └── user_repository.py
│   ├── app.py
│   ├── config.py
│   └── __init__.py
├── utils/
├── tests/
├── docs/
├── data/
├── main.py
├── config.ini
├── requirements.txt
└── setup.py

Arquitectura por Capas
----------------------
1. Models: define las estructuras de datos y validaciones.
2. Services: contiene la lógica de negocio y el procesamiento.
3. Repositories: abstrae el acceso y persistencia de datos.
4. App: orquesta la ejecución y el flujo de la aplicación.

Beneficios
----------
- Código más limpio y fácil de mantener.
- Separación de responsabilidades.
- Mayor claridad para pruebas y extensiones.
- Preparado para cambiar la capa de datos sin tocar el negocio.

Uso rápido
----------
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py

Ejecutar pruebas
----------------
python -m pytest tests/test_main.py -v

Cambios destacados
------------------
- Nuevo diseño por capas: `models/`, `services/`, `repositories/`.
- `src/app.py` simplificado como orquestador.
- Modelos con validación y serialización.
- Servicios independientes de negocio.
- Repositorios que abstraen la persistencia.
- Versión actualizada a 2.0.0.

Documentación
-------------
- docs/ARCHITECTURE.txt : explicación de la arquitectura por capas.
- docs/INSTALLATION.txt : guía de instalación.
- docs/USAGE.txt : uso de la aplicación.
- docs/TESTING.txt : ejecución de pruebas.

Licencia
--------
MIT License - Libre para usar en proyectos personales y educativos.

© Python Main - Arquitectura por Capas
